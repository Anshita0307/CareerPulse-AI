    from __future__ import annotations

    import argparse
    import base64
    import json
    import mimetypes
    import os
    import posixpath
    from http import HTTPStatus
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from typing import Any
    from urllib.parse import unquote, urlparse

    from backend.engine import build_full_intelligence_report
    from backend.llm_client import generate_ai_coaching
    from backend.parser import extract_text_from_upload, parse_resume
    from backend.storage import Storage
    from backend.taxonomy import (
        COMPANY_TIERS,
        INTEREST_OPTIONS,
        ROLE_BENCHMARKS,
        SAMPLE_PERSONAS,
        SKILL_CATALOG,
        SKILL_CATEGORIES,
    )

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
    DEFAULT_DB_PATH = os.path.join(BASE_DIR, "data", "career_intel.db")

    STATIC_MIME_TYPES = {
        ".html": "text/html; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".js": "application/javascript; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".svg": "image/svg+xml",
        ".png": "image/png",
    }


    def _build_markdown_export(profile: dict[str, Any], report: dict[str, Any], progress: dict[str, Any]) -> str:
        s = report["summary"]
        gap = report["gap_analysis"]
        road = report["roadmap"]
        ip = report["interview_plan"]

        lines = [
            f"# Career & Placement Intelligence Report — {s['student_name']}",
            f"**Target Role:** {s['target_role_title']} ({s['company_tier_label']})",
            f"**Placement Readiness Index:** {s['readiness_index']}/100 ({s['readiness_band']})",
            f"**Resume ATS Score:** {s['ats_score']}/100 | **Target Role Fit:** {s['target_role_fit']}%",
            "",
            "## Career Goal",
            profile.get("career_goal") or "Not specified",
            "",
            "## Prioritized Skill-Gap Analysis",
            f"- Skill Coverage: **{gap['coverage_pct']}%** | Critical Skill Readiness: **{gap['critical_satisfaction_pct']}%**",
            f"- Estimated Effort to Close Gaps: **{gap['total_hours_to_close']} hrs**",
            "",
            "| Skill | Current | Target | Importance | Est. Hours |",
            "|---|---:|---:|---|---:|",
        ]
        for item in gap["prioritized_gaps"]:
            lines.append(
                f"| {item['skill']} | {item['current_label']} ({item['current_level']}/5) | "
                f"{item['target_label']} ({item['target_level']}/5) | {item['importance'].upper()} | {item['estimated_hours']}h |"
            )

        lines.extend(["", "## Personalized Career Roadmap", f"Timeline: {road['timeline_weeks']} weeks @ {road['weekly_hours']} hrs/week
        ({road['pacing_status']})", ""])
        for m in road["milestones"]:
            done = progress.get(m["id"], {}).get("completed", False)
            mark = "x" if done else " "
            lines.append(f"### [{mark}] Week {m['week']}: {m['title']} ({m['phase_name']})")
            for t in m["tasks"]:
                lines.append(f"- {t}")
            lines.append(f"- **Deliverable:** {m['deliverable']}")
            lines.append("")

        lines.extend(["## Tailored Capstone Projects"])
        for c in road["capstones"]:
            lines.append(f"### {c['title']}")
            lines.append(f"- **Skills Targeted:** {', '.join(c['target_skills'])}")
            lines.append(f"- **Resume Bullet Template:** {c['resume_bullet_template']}")
            lines.append("")

        lines.extend(["## Interview Preparation Plan", f"Strategy: {ip['tier_strategy']}", ""])
        for r in ip["loop_breakdown"]:
            lines.append(f"- **{r['round']}** ({r['weight_pct']}% | ~{r['weekly_hours']} hrs/wk): {r['focus']}")
        lines.append("")
        lines.append("### DSA & Coding Sheet")
        for d in ip["dsa_plan"]:
            lines.append(f"- **{d['topic']}** ({d['priority']} priority) — {d['target_problems']} problems")

        return "\n".join(lines)


    class CareerHTTPServer(ThreadingHTTPServer):
        """HTTP Server carrying shared Storage instance."""

        allow_reuse_address = True

        def __init__(self, server_address: tuple[str, int], storage: Storage) -> None:
            self.storage = storage
            super().__init__(server_address, CareerRequestHandler)


    class CareerRequestHandler(BaseHTTPRequestHandler):
        """REST API & static SPA request handler."""

        server_version = "CareerPulseAI/1.0"

        def log_message(self, format: str, *args: Any) -> None:
            if os.environ.get("CAREER_PULSE_QUIET") != "1":
                super().log_message(format, *args)

        def _send_json(self, payload: Any, status: int = HTTPStatus.OK) -> None:
            raw = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)

        def _send_text(self, content: str, content_type: str = "text/plain; charset=utf-8", status: int = HTTPStatus.OK, filename: str | None =
        None) -> None:
            raw = content.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(raw)))
            if filename:
                self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
            self.end_headers()
            self.wfile.write(raw)

        def _read_json_body(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0") or 0)
            if length <= 0:
                return {}
            if length > 8 * 1024 * 1024:
                raise ValueError("Payload exceeds 8 MB limit.")
            raw = self.rfile.read(length)
            return json.loads(raw.decode("utf-8"))

        def _serve_static(self, rel_path: str) -> None:
            clean = posixpath.normpath(unquote(rel_path)).lstrip("/")
            if clean.startswith("..") or "/.." in clean:
                self._send_json({"error": "Forbidden"}, HTTPStatus.FORBIDDEN)
                return
            full_path = os.path.join(FRONTEND_DIR, clean.replace("/", os.sep))
            if not os.path.isfile(full_path):
                self._send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
                return
            ext = os.path.splitext(full_path)[1].lower()
            ctype = STATIC_MIME_TYPES.get(ext) or mimetypes.guess_type(full_path)[0]
            with open(full_path, "rb") as f:
                data = f.read()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", ctype or "application/octet-stream")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path

            if path == "/favicon.ico":
                self.send_response(HTTPStatus.NO_CONTENT)
                self.end_headers()
                return
            if path == "/" or path == "/index.html":
                self._serve_static("index.html")
                return
            if path.startswith("/static/"):
                self._serve_static(path[len("/static/"):])
                return

            storage: Storage = self.server.storage  # type: ignore[attr-defined]

            if path == "/api/health":
                self._send_json({"status": "ok", "service": "CareerPulse AI"})
                return

            if path == "/api/bootstrap":
                profile = storage.get_profile("default")
                report = build_full_intelligence_report(profile)
                progress = storage.get_milestone_progress("default")
                practice = storage.get_interview_practice("default")
                llm_settings = storage.get_llm_settings(include_secret=False)
                self._send_json({
                    "taxonomy": {
                        "roles": [
                            {"id": r["id"], "title": r["title"], "tagline": r["tagline"]}
                            for r in ROLE_BENCHMARKS.values()
                        ],
                        "company_tiers": list(COMPANY_TIERS.values()),
                        "interests": INTEREST_OPTIONS,
                        "skill_categories": SKILL_CATEGORIES,
                        "skills": {k: {"category": v["category"]} for k, v in sorted(SKILL_CATALOG.items())},
                        "personas": [
                            {"id": p["id"], "label": p["label"], "target_role": p["target_role"]}
                            for p in SAMPLE_PERSONAS
                        ],
                    },
                    "profile": profile,
                    "report": report,
                    "progress": progress,
                    "interview_practice": practice,
                    "llm_settings": llm_settings,
                })
                return

            if path == "/api/export/markdown":
                profile = storage.get_profile("default")
                report = build_full_intelligence_report(profile)
                progress = storage.get_milestone_progress("default")
                md = _build_markdown_export(profile, report, progress)
                self._send_text(md, "text/markdown; charset=utf-8", HTTPStatus.OK, filename="career-placement-plan.md")
                return

            self._send_json({"error": f"Unknown endpoint: {path}"}, HTTPStatus.NOT_FOUND)

        def do_POST(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path
            storage: Storage = self.server.storage  # type: ignore[attr-defined]

            try:
                body = self._read_json_body()
            except (json.JSONDecodeError, ValueError) as exc:
                self._send_json({"error": f"Invalid JSON request: {exc}"}, HTTPStatus.BAD_REQUEST)
                return

            if path == "/api/profile":
                saved = storage.save_profile(body, "default")
                report = build_full_intelligence_report(saved)
                self._send_json({"profile": saved, "report": report})
                return

            if path == "/api/persona":
                persona_id = body.get("persona_id")
                persona = next((p for p in SAMPLE_PERSONAS if p["id"] == persona_id), None)
                if not persona:
                    self._send_json({"error": "Persona not found"}, HTTPStatus.NOT_FOUND)
                    return
                saved = storage.save_profile(
                    {
                        "id": "default",
                        "name": persona["name"],
                        "degree": persona["degree"],
                        "target_role": persona["target_role"],
                        "company_tier": persona["company_tier"],
                        "timeline_weeks": persona["timeline_weeks"],
                        "weekly_hours": persona["weekly_hours"],
                        "interests": persona["interests"],
                        "career_goal": persona["career_goal"],
                        "resume_text": persona["resume_text"],
                        "manual_skills": {},
                    },
                    "default",
                )
                report = build_full_intelligence_report(saved)
                self._send_json({
                    "profile": saved,
                    "report": report,
                    "progress": storage.get_milestone_progress("default"),
                    "interview_practice": storage.get_interview_practice("default"),
                })
                return

            if path == "/api/parse-resume":
                if body.get("content_base64"):
                    try:
                        raw_bytes = base64.b64decode(body["content_base64"])
                        text = extract_text_from_upload(body.get("filename", "resume.txt"), raw_bytes)
                    except Exception as exc:
                        self._send_json({"error": f"Failed to parse uploaded file: {exc}"}, HTTPStatus.BAD_REQUEST)
                        return
                else:
                    text = body.get("resume_text", "")
                analysis = parse_resume(text)
                self._send_json({"extracted_text": text, "resume_analysis": analysis})
                return

            if path == "/api/roadmap/milestone":
                milestone_id = str(body.get("milestone_id") or "").strip()
                if not milestone_id:
                    self._send_json({"error": "milestone_id is required"}, HTTPStatus.BAD_REQUEST)
                    return
                completed = bool(body.get("completed", False))
                notes = str(body.get("notes") or "")
                progress = storage.set_milestone_progress(milestone_id, completed, notes, "default")
                self._send_json({"progress": progress})
                return

            if path == "/api/interview/practice":
                question_id = str(body.get("question_id") or "").strip()
                if not question_id:
                    self._send_json({"error": "question_id is required"}, HTTPStatus.BAD_REQUEST)
                    return
                answer_text = str(body.get("answer_text") or "")
                confidence_score = int(body.get("confidence_score") or 0)
                ai_feedback = str(body.get("ai_feedback") or "")
                practice = storage.save_interview_practice(
                    question_id, answer_text, confidence_score, ai_feedback, "default"
                )
                self._send_json({"interview_practice": practice})
                return

            if path == "/api/coach":
                mode = str(body.get("mode") or "strategy")
                profile = storage.get_profile("default")
                report = build_full_intelligence_report(profile)
                top_gaps = [g["skill"] for g in report["gap_analysis"]["prioritized_gaps"][:4]]
                context = {
                    "target_role": report["summary"]["target_role_title"],
                    "company_tier": report["summary"]["company_tier_label"],
                    "readiness_index": report["summary"]["readiness_index"],
                    "career_goal": profile.get("career_goal", ""),
                    "resume_text": profile.get("resume_text", ""),
                    "top_gaps": top_gaps,
                    "question": body.get("question", ""),
                    "rubric": body.get("rubric", []),
                    "answer": body.get("answer", ""),
                }
                llm_settings = storage.get_llm_settings(include_secret=True)
                coaching = generate_ai_coaching(mode, context, llm_settings)
                self._send_json(coaching)
                return

            if path == "/api/settings/llm":
                provider = str(body.get("provider") or "local")
                model = str(body.get("model") or "")
                api_key = body.get("api_key")
                saved = storage.save_llm_settings(provider, model, api_key)
                self._send_json({"llm_settings": saved})
                return

            self._send_json({"error": f"Unknown endpoint: {path}"}, HTTPStatus.NOT_FOUND)


    def create_server(host: str = "127.0.0.1", port: int = 8765, db_path: str = DEFAULT_DB_PATH) -> CareerHTTPServer:
        """Create and configure the CareerPulse AI HTTP server."""
        storage = Storage(db_path=db_path)
        return CareerHTTPServer((host, port), storage)


    def main() -> None:
        parser = argparse.ArgumentParser(description="CareerPulse AI — Personal Career & Placement Intelligence System")
        parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
        parser.add_argument("--port", type=int, default=8765, help="Bind port (default: 8765)")
        parser.add_argument("--db", default=DEFAULT_DB_PATH, help="SQLite database path")
        args = parser.parse_args()

        server = create_server(host=args.host, port=args.port, db_path=args.db)
        print(f"CareerPulse AI running at http://{args.host}:{args.port}")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down CareerPulse AI...")
        finally:
            server.server_close()


    if __name__ == "__main__":
        main()

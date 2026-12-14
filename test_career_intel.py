from __future__ import annotations

import base64
import io
import json
import os
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
import zipfile
import zlib

os.environ["CAREER_PULSE_QUIET"] = "1"

from app import create_server
from engine import build_full_intelligence_report
from parser import extract_text_from_upload, parse_resume
from taxonomy import SAMPLE_PERSONAS


class TestResumeParser(unittest.TestCase):
        def test_boundary_matching_avoids_false_positives(self) -> None:
            text = "I am a happy and good student who writes clean documentation."
            res = parse_resume(text)
            detected = res["detected_skills"]
            self.assertNotIn("Go", detected)
            self.assertNotIn("Python", detected)

        def test_detects_skills_metrics_and_sections(self) -> None:
            sample = SAMPLE_PERSONAS[0]["resume_text"]
            res = parse_resume(sample)
            self.assertIn("Python", res["detected_skills"])
            self.assertIn("FastAPI / Django / Flask", res["detected_skills"])
            self.assertIn("PostgreSQL", res["detected_skills"])
            self.assertIn("Docker & Containers", res["detected_skills"])
            self.assertGreaterEqual(res["ats_score"], 70)
            self.assertGreaterEqual(len(res["quantified_metrics"]), 3)
            self.assertIn("experience", res["sections_found"])
            self.assertIn("projects", res["sections_found"])

        def test_docx_upload_extraction(self) -> None:
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w") as zf:
                xml = (
                    '<?xml version="1.0" encoding="UTF-8"?>'
                    '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                    "<w:body><w:p><w:r><w:t>Built Python FastAPI microservices with Docker and PostgreSQL.</w:t></w:r></w:p></w:body>"
                    "</w:document>"
                )
                zf.writestr("word/document.xml", xml)
            extracted = extract_text_from_upload("resume.docx", buf.getvalue())
            self.assertIn("Python FastAPI microservices", extracted)

        def test_pdf_stream_extraction(self) -> None:
            stream_content = zlib.compress(b"BT (Skills: React TypeScript Node.js PostgreSQL) Tj ET")
            pdf_bytes = (
                b"%PDF-1.4\n1 0 obj\n<< /Length "
                + str(len(stream_content)).encode("ascii")
                + b" /Filter /FlateDecode >>\nstream\n"
                + stream_content
                + b"\nendstream\nendobj\n%%EOF"
            )
            extracted = extract_text_from_upload("resume.pdf", pdf_bytes)
            self.assertIn("React TypeScript", extracted)


class TestIntelligenceEngine(unittest.TestCase):
    def test_full_report_across_personas(self) -> None:
        for persona in SAMPLE_PERSONAS:
            report = build_full_intelligence_report(persona)
            summary = report["summary"]
            self.assertGreaterEqual(summary["readiness_index"], 1)
            self.assertLessEqual(summary["readiness_index"], 100)
            self.assertEqual(len(report["roadmap"]["milestones"]), persona["timeline_weeks"])
            self.assertEqual(len(report["roadmap"]["capstones"]), 3)
            self.assertEqual(len(report["gap_analysis"]["radar_axes"]), 6)
            loop_sum = sum(r["weight_pct"] for r in report["interview_plan"]["loop_breakdown"])
            self.assertEqual(loop_sum, 100)

        def test_company_tier_adjusts_target_levels(self) -> None:
            base_profile = {
                "name": "Test Student",
                "target_role": "sde",
                "timeline_weeks": 8,
                "weekly_hours": 12,
                "interests": ["Distributed Systems"],
                "resume_text": "Skills: Python, SQL, Git, Data Structures",
                "manual_skills": {"Data Structures & Algorithms": 4},
            }
            faang = build_full_intelligence_report({**base_profile, "company_tier": "faang"})
            startup = build_full_intelligence_report({**base_profile, "company_tier": "startup"})
            faang_dsa = next(i for i in faang["gap_analysis"]["all_items"] if i["skill"] == "Data Structures & Algorithms")
            startup_dsa = next(i for i in startup["gap_analysis"]["all_items"] if i["skill"] == "Data Structures & Algorithms")
            self.assertEqual(faang_dsa["target_level"], 5)
            self.assertEqual(startup_dsa["target_level"], 4)


    class TestHTTPServerIntegration(unittest.TestCase):
        def setUp(self) -> None:
            self.tmp_dir = tempfile.TemporaryDirectory()
            self.db_path = os.path.join(self.tmp_dir.name, "test_career.db")
            self.server = create_server(host="127.0.0.1", port=0, db_path=self.db_path)
            self.port = self.server.server_address[1]
            self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
            self.thread.start()

        def tearDown(self) -> None:
            self.server.shutdown()
            self.server.server_close()
            self.thread.join(timeout=3)
            self.tmp_dir.cleanup()

        def _request(self, path: str, method: str = "GET", body: dict | None = None) -> tuple[int, dict | str]:
            url = f"http://127.0.0.1:{self.port}{path}"
            data = json.dumps(body).encode("utf-8") if body is not None else None
            headers = {"Content-Type": "application/json"} if body is not None else {}
            req = urllib.request.Request(url, data=data, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=5) as resp:
                    raw = resp.read().decode("utf-8")
                    ctype = resp.headers.get("Content-Type", "")
                    if "application/json" in ctype:
                        return resp.status, json.loads(raw)
                    return resp.status, raw
            except urllib.error.HTTPError as err:
                raw = err.read().decode("utf-8")
                return err.code, json.loads(raw)

        def test_end_to_end_api_flow(self) -> None:
            code, html = self._request("/")
            self.assertEqual(code, 200)
            self.assertIn("CareerPulse AI", html)

            code, boot = self._request("/api/bootstrap")
            self.assertEqual(code, 200)
            self.assertIn("taxonomy", boot)
            self.assertIn("report", boot)

            code, updated = self._request(
                "/api/profile",
                method="POST",
                body={
                    "name": "Priya Patel",
                    "degree": "B.Tech Data Science",
                    "target_role": "data_scientist",
                    "company_tier": "enterprise",
                    "timeline_weeks": 6,
                    "weekly_hours": 14,
                    "interests": ["Data Engineering & Analytics"],
                    "career_goal": "Land a Data Scientist role.",
                    "resume_text": "Skills: Python, SQL, Pandas, Statistics, Git",
                    "manual_skills": {"SQL": 4},
                },
            )
            self.assertEqual(code, 200)
            self.assertEqual(updated["profile"]["name"], "Priya Patel")
            self.assertEqual(len(updated["report"]["roadmap"]["milestones"]), 6)

            code, m_res = self._request(
                "/api/roadmap/milestone",
                method="POST",
                body={"milestone_id": "week-1", "completed": True},
            )
            self.assertEqual(code, 200)
            self.assertTrue(m_res["progress"]["week-1"]["completed"])

            code, coach_res = self._request(
                "/api/coach",
                method="POST",
                body={
                    "mode": "interview_eval",
                    "question": "Check A/B test early stopping",
                    "rubric": ["Catches peeking bias", "Checks SRM"],
                    "answer": "Stopping early causes peeking bias and inflates false positives. I would also check sample ratio mismatch (SRM) and guardrail metrics."});
            self.assertEqual(code, 200)
            self.assertEqual(coach_res["source"], "local-engine")
            self.assertIn("Local Rubric Score:", coach_res["feedback"])

            code, prac_res = self._request(
                "/api/interview/practice",
                method="POST",
                body={
                    "question_id": "ds-1",
                    "answer_text": "Check peeking bias and SRM.",
                    "confidence_score": 4,
                    "ai_feedback": coach_res["feedback"],
                },
            )
            self.assertEqual(code, 200)
            self.assertEqual(prac_res["interview_practice"]["ds-1"]["confidence_score"], 4)

            code, settings_res = self._request(
                "/api/settings/llm",
                method="POST",
                body={"provider": "gemini", "model": "gemini-2.5-flash", "api_key": "secret-test-key-9876"},
            )
            self.assertEqual(code, 200)
            self.assertTrue(settings_res["llm_settings"]["has_api_key"])
            self.assertEqual(settings_res["llm_settings"]["api_key_masked"], "...9876")
            self.assertNotIn("api_key", settings_res["llm_settings"])

            b64 = base64.b64encode(b"Experience: Software Intern\nBuilt Python REST APIs and SQL schemas.").decode("ascii")
            code, parse_res = self._request(
                "/api/parse-resume",
                method="POST",
                body={"filename": "cv.txt", "content_base64": b64},
            )
            self.assertEqual(code, 200)
            self.assertIn("Python", parse_res["resume_analysis"]["detected_skills"])

            code, md = self._request("/api/export/markdown")
            self.assertEqual(code, 200)
            self.assertIn("Career & Placement Intelligence Report", md)
            self.assertIn("[x] Week 1:", md)

            code, _ = self._request("/static/../app.py")
            self.assertIn(code, (403, 404))


    class TestFrontendConsistency(unittest.TestCase):
        def test_frontend_dom_ids_exist(self) -> None:
            import re

            base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            with open(os.path.join(base, "frontend", "index.html"), encoding="utf-8") as f:
                html = f.read()
            with open(os.path.join(base, "frontend", "app.js"), encoding="utf-8") as f:
                js = f.read()

            html_ids = set(re.findall(r'id="([^"]+)"', html))
            used_ids = set(re.findall(r'\$\("([^"]+)"\)', js))
            dynamic_ids = {
                "mockAnswerInput",
                "mockConfidenceSelect",
                "savePracticeBtn",
                "evalPracticeBtn",
                "mockFeedbackBox",
            }
            missing = used_ids - html_ids - dynamic_ids
            self.assertEqual(missing, set())


    if __name__ == "__main__":
        unittest.main()
from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from typing import Any


def _call_gemini(api_key: str, model: str, prompt: str) -> str:
        chosen_model = model.strip() or "gemini-2.5-flash"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{chosen_model}:generateContent?key={api_key}"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.4, "maxOutputTokens": 900},
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=25) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        candidates = body.get("candidates") or []
        if not candidates:
            raise ValueError("Gemini returned no candidates.")
        parts = candidates[0].get("content", {}).get("parts", [])
        return "\n".join(p.get("text", "") for p in parts).strip()


def _call_openai(api_key: str, model: str, prompt: str) -> str:
        chosen_model = model.strip() or "gpt-4o-mini"
        url = "https://api.openai.com/v1/chat/completions"
        payload = {
            "model": chosen_model,
            "messages": [
                {"role": "system", "content": "You are a concise, senior technical career coach and bar-raiser interviewer."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.4,
            "max_tokens": 900,
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=25) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        choices = body.get("choices") or []
        if not choices:
            raise ValueError("OpenAI returned no choices.")
        return choices[0]["message"]["content"].strip()


def generate_ai_coaching(
        mode: str,
        context: dict[str, Any],
        llm_settings: dict[str, Any],
    ) -> dict[str, Any]:
        """Run live LLM coaching if configured, or return structured local intelligence."""
        provider = llm_settings.get("provider", "local")
        api_key = llm_settings.get("api_key", "")
        model = llm_settings.get("model", "")

        if mode == "resume_critique":
            prompt = (
                f"Target Role: {context.get('target_role')}\n"
                f"Company Tier: {context.get('company_tier')}\n"
                f"Top Missing Gaps: {', '.join(context.get('top_gaps', []))}\n"
                f"Resume Text:\n{context.get('resume_text', '')[:3000]}\n\n"
                "Provide:\n"
                "1) 3 rewritten, quantified XYZ-format resume bullets tailored to the target role.\n"
                "2) Top 3 high-impact fixes before applying."
            )
        elif mode == "interview_eval":
            prompt = (
                f"Role: {context.get('target_role')}\n"
                f"Question: {context.get('question')}\n"
                f"Expected Rubric Points: {', '.join(context.get('rubric', []))}\n"
                f"Candidate Answer:\n{context.get('answer', '')[:2500]}\n\n"
                "Evaluate the candidate answer concisely: give a score /10, list strengths, missing rubric points, and 1 crisp model upgrade."
            )
        else:
            prompt = (
                f"Student Goal: {context.get('career_goal')}\n"
                f"Target Role: {context.get('target_role')} ({context.get('company_tier')})\n"
                f"Readiness Score: {context.get('readiness_index')}/100\n"
                f"Top Gaps: {', '.join(context.get('top_gaps', []))}\n"
                "Give a 4-bullet strategic placement coaching memo."
            )

        if provider in ("gemini", "openai") and api_key:
            try:
                text = _call_gemini(api_key, model, prompt) if provider == "gemini" else _call_openai(api_key, model, prompt)
                return {"source": f"live:{provider}", "feedback": text}
            except (urllib.error.URLError, urllib.error.HTTPError, ValueError, KeyError, TimeoutError) as exc:
                fallback = _local_coaching_fallback(mode, context)
                fallback["warning"] = f"Live {provider} call failed ({exc}); used local intelligence engine."
                return fallback

        return _local_coaching_fallback(mode, context)


def _local_coaching_fallback(mode: str, context: dict[str, Any]) -> dict[str, Any]:
        """Deterministic, high-signal local coaching when no external API key is active."""
        if mode == "interview_eval":
            answer = (context.get("answer") or "").strip()
            rubric = context.get("rubric") or []
            if len(answer.split()) < 15:
                return {
                    "source": "local-engine",
                    "feedback": (
                        "Score: 3/10 — Your draft is too brief for an interview round. Expand your explanation to cover "
                        f"all key rubric pillars: {'; '.join(rubric)}. Include concrete time/space complexity or system trade-offs."
                    ),
                }
            lower_ans = answer.lower()
            matched = []
            missed = []
            for point in rubric:
                keywords = [w for w in re.findall(r"[a-zA-Z0-9]+", point.lower()) if len(w) > 3]
                if any(k in lower_ans for k in keywords):
                    matched.append(point)
                else:
                    missed.append(point)
            score = min(10, 4 + round((len(matched) / max(1, len(rubric))) * 5) + (1 if len(answer.split()) >= 60 else 0))
            lines = [f"Local Rubric Score: {score}/10"]
            if matched:
                lines.append(f"Covered Well: {', '.join(matched)}")
            if missed:
                lines.append(f"Missing / Strengthen: {', '.join(missed)}")
            lines.append("Tip: Anchor your closing sentence on edge cases, failure handling, or measurable complexity.")
            return {"source": "local-engine", "feedback": "\n".join(lines)}

        if mode == "resume_critique":
            gaps = context.get("top_gaps") or ["System Design", "Testing"]
            role = context.get("target_role") or "Target Role"
            return {
                "source": "local-engine",
                "feedback": (
                    f"Local Resume Upgrade Playbook for {role}:\n"
                    f"1. Bullet Upgrade Pattern (XYZ): 'Engineered [Component] using [Stack], improving [Metric] by [X%] across [N] users.'\n"
                    f"2. Gap Keyword Alignment: Add hands-on evidence for {', '.join(gaps[:3])} inside Projects rather than only listing them in Skills.\n"
                    f"3. Reviewer Scan Test: Ensure every project starts with scale/purpose, mentions 1 architectural trade-off, and ends with a verified number."
                ),
            }

        gaps = context.get("top_gaps") or []
        return {
            "source": "local-engine",
            "feedback": (
                f"Strategic Placement Memo ({context.get('target_role', 'Target Role')}):\n"
                f"• Prioritize closing {', '.join(gaps[:2]) or 'core interview depth'} in Weeks 1-3 before broad applications.\n"
                "• Pair every week of DSA drills with 1 concrete code artifact or architecture write-up so your resume backs up your interview claims.\n"
                "• Re-run your Readiness Score each Sunday after checking off milestones to verify progress."
            ),
        }
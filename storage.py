from __future__ import annotations

import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from typing import Any, Iterator

from taxonomy import SAMPLE_PERSONAS


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class Storage:
    """Thread-safe lightweight SQLite wrapper."""

    def __init__(self, db_path: str = "data/career_intel.db") -> None:
        self.db_path = db_path
        parent = os.path.dirname(os.path.abspath(db_path))
        if parent and not os.path.isdir(parent):
            os.makedirs(parent, exist_ok=True)
        self._init_schema()
        self._seed_default_profile()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        try:
            with conn:
                    yield conn
        finally:
                conn.close()

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS profiles (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                degree TEXT DEFAULT '',
                target_role TEXT NOT NULL DEFAULT 'sde',
                company_tier TEXT NOT NULL DEFAULT 'enterprise',
                timeline_weeks INTEGER NOT NULL DEFAULT 12,
                weekly_hours INTEGER NOT NULL DEFAULT 15,
                interests_json TEXT NOT NULL DEFAULT '[]',
                career_goal TEXT DEFAULT '',
                resume_text TEXT DEFAULT '',
                manual_skills_json TEXT NOT NULL DEFAULT '{}',
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS milestone_progress (
                profile_id TEXT NOT NULL,
                milestone_id TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                notes TEXT DEFAULT '',
                updated_at TEXT NOT NULL,
                PRIMARY KEY (profile_id, milestone_id)
            );

            CREATE TABLE IF NOT EXISTS interview_practice (
                profile_id TEXT NOT NULL,
                question_id TEXT NOT NULL,
                answer_text TEXT DEFAULT '',
                confidence_score INTEGER NOT NULL DEFAULT 0,
                ai_feedback TEXT DEFAULT '',
                updated_at TEXT NOT NULL,
                PRIMARY KEY (profile_id, question_id)
            );

            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            """
        )

    def _seed_default_profile(self) -> None:
        with self._connect() as conn:
           row = conn.execute("SELECT COUNT(*) AS cnt FROM profiles").fetchone()
        if row and row["cnt"] == 0:
            default = SAMPLE_PERSONAS[0]
            self.save_profile(
                {
                    "id": "default",
                    "name": default["name"],
                    "degree": default["degree"],
                    "target_role": default["target_role"],
                    "company_tier": default["company_tier"],
                    "timeline_weeks": default["timeline_weeks"],
                    "weekly_hours": default["weekly_hours"],
                    "interests": default["interests"],
                    "career_goal": default["career_goal"],
                    "resume_text": default["resume_text"],
                    "manual_skills": {},
                }
            )

    def get_profile(self, profile_id: str = "default") -> dict[str, Any]:
        with self._connect() as conn:
           row = conn.execute("SELECT * FROM profiles WHERE id = ?", (profile_id,)).fetchone()
        if not row:
            row = conn.execute("SELECT * FROM profiles LIMIT 1").fetchone()
        if not row:
            raise KeyError(f"Profile '{profile_id}' not found")
        return {
            "id": row["id"],
            "name": row["name"],
            "degree": row["degree"],
            "target_role": row["target_role"],
            "company_tier": row["company_tier"],
            "timeline_weeks": row["timeline_weeks"],
            "weekly_hours": row["weekly_hours"],
            "interests": json.loads(row["interests_json"]),
            "career_goal": row["career_goal"],
            "resume_text": row["resume_text"],
            "manual_skills": json.loads(row["manual_skills_json"]),
            "updated_at": row["updated_at"],
        }

    def save_profile(self, data: dict[str, Any], profile_id: str = "default") -> dict[str, Any]:
        pid = data.get("id") or profile_id
        now = _now_iso()
        interests = data.get("interests") or []
        manual_skills = data.get("manual_skills") or {}
        with self._connect() as conn:
            conn.execute(
            """
            INSERT INTO profiles (
                id, name, degree, target_role, company_tier,
                timeline_weeks, weekly_hours, interests_json,
                career_goal, resume_text, manual_skills_json, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name = excluded.name,
                degree = excluded.degree,
                target_role = excluded.target_role,
                company_tier = excluded.company_tier,
                timeline_weeks = excluded.timeline_weeks,
                weekly_hours = excluded.weekly_hours,
                interests_json = excluded.interests_json,
                career_goal = excluded.career_goal,
                resume_text = excluded.resume_text,
                manual_skills_json = excluded.manual_skills_json,
                updated_at = excluded.updated_at
            """,
            (
                pid,
                str(data.get("name") or "Student").strip(),
                str(data.get("degree") or "").strip(),
                str(data.get("target_role") or "sde"),
                str(data.get("company_tier") or "enterprise"),
                max(4, min(24, int(data.get("timeline_weeks") or 12))),
                max(5, min(40, int(data.get("weekly_hours") or 15))),
                json.dumps(interests),
                str(data.get("career_goal") or "").strip(),
                str(data.get("resume_text") or ""),
                json.dumps(manual_skills),
                now,
            ),
        )
        return self.get_profile(pid)

    def get_milestone_progress(self, profile_id: str = "default") -> dict[str, dict[str, Any]]:
        with self._connect() as conn:
           rows = conn.execute(
            "SELECT milestone_id, completed, notes, updated_at FROM milestone_progress WHERE profile_id = ?",
            (profile_id,),
        ).fetchall()
        return {
        r["milestone_id"]: {
            "completed": bool(r["completed"]),
            "notes": r["notes"] or "",
            "updated_at": r["updated_at"],
        }
        for r in rows
    }

    def set_milestone_progress(
        self,
    milestone_id: str,
    completed: bool,
    notes: str = "",
    profile_id: str = "default",
) -> dict[str, dict[str, Any]]:
       with self._connect() as conn:
        conn.execute(
            """
            INSERT INTO milestone_progress (profile_id, milestone_id, completed, notes, updated_at)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(profile_id, milestone_id) DO UPDATE SET
                completed = excluded.completed,
                notes = excluded.notes,
                updated_at = excluded.updated_at
            """,
            (profile_id, milestone_id, 1 if completed else 0, notes, _now_iso()),
        )
       return self.get_milestone_progress(profile_id)

    def get_interview_practice(self, profile_id: str = "default") -> dict[str, dict[str, Any]]:
       with self._connect() as conn:
        rows = conn.execute(
            "SELECT question_id, answer_text, confidence_score, ai_feedback, updated_at FROM interview_practice WHERE profile_id = ?",
            (profile_id,),
        ).fetchall()
       return {
        r["question_id"]: {
            "answer_text": r["answer_text"] or "",
            "confidence_score": int(r["confidence_score"] or 0),
            "ai_feedback": r["ai_feedback"] or "",
            "updated_at": r["updated_at"],
        }
        for r in rows
    }

    def save_interview_practice(
     self,
     question_id: str,
     answer_text: str,
     confidence_score: int,
     ai_feedback: str = "",
     profile_id: str = "default",
 ) -> dict[str, dict[str, Any]]:
     score = max(0, min(5, int(confidence_score or 0)))
     with self._connect() as conn:
        conn.execute(
            """
            INSERT INTO interview_practice (profile_id, question_id, answer_text, confidence_score, ai_feedback, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(profile_id, question_id) DO UPDATE SET
                answer_text = excluded.answer_text,
                confidence_score = excluded.confidence_score,
                ai_feedback = excluded.ai_feedback,
                updated_at = excluded.updated_at
            """,
            (profile_id, question_id, answer_text, score, ai_feedback, _now_iso()),
        )
        return self.get_interview_practice(profile_id)

def get_llm_settings(self, include_secret: bool = False) -> dict[str, Any]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT key, value FROM settings"
            ).fetchall()

        kv = {r["key"]: r["value"] for r in rows}
        api_key = kv.get("llm_api_key", "")

        result = {
            "provider": kv.get("llm_provider", "local"),
            "model": kv.get("llm_model", ""),
            "has_api_key": bool(api_key),
            "api_key_masked": f"...{api_key[-4:]}" if len(api_key) >= 4 else "",
        }

        if include_secret:
            result["api_key"] = api_key

        return result

def save_llm_settings(self, provider: str, model: str, api_key: str | None = None) -> dict[str, Any]:
        with self._connect() as conn:
            conn.execute(
            "INSERT INTO settings (key, value) VALUES ('llm_provider', ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (provider or "local",),
        )
        conn.execute(
            "INSERT INTO settings (key, value) VALUES ('llm_model', ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (model or "",),
        )
        if api_key is not None:
            conn.execute(
                "INSERT INTO settings (key, value) VALUES ('llm_api_key', ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                (api_key.strip(),),
            )
            return self.get_llm_settings(include_secret=False)
from __future__ import annotations

import io
import re
import xml.etree.ElementTree as ET
import zipfile
import zlib
from typing import Any

from taxonomy import ALIAS_TO_SKILL, SKILL_CATALOG

ACTION_VERBS = {
        "architected", "automated", "built", "collaborated", "created", "decreased",
        "delivered", "deployed", "designed", "developed", "engineered", "enhanced",
        "established", "executed", "fine-tuned", "implemented", "improved", "increased",
        "integrated", "launched", "led", "mentored", "migrated", "optimized",
        "orchestrated", "reduced", "refactored", "researched", "scaled", "shipped",
        "streamlined", "tested", "trained",
    }

SECTION_PATTERNS = {
        "education": re.compile(r"\b(education|academic|university|college|b\.?tech|b\.?e\.?|b\.?s\.?|m\.?s\.?)\b", re.I),
        "experience": re.compile(r"\b(experience|internship|intern|employment|work history)\b", re.I),
        "projects": re.compile(r"\b(projects?|capstone|built|portfolio)\b", re.I),
        "skills": re.compile(r"\b(skills|technologies|tech stack|tools|frameworks)\b", re.I),
        "achievements": re.compile(r"\b(achievements?|hackathons?|awards?|certifications?|leadership|honors?)\b", re.I),
    }


def extract_text_from_upload(filename: str, raw_bytes: bytes) -> str:
    """Extract plain text from .txt, .md, .docx, or .pdf bytes using Python stdlib."""
    lower = (filename or "").lower()
    if lower.endswith(".docx"):
        return _extract_docx_text(raw_bytes)
    if lower.endswith(".pdf"):
        return _extract_pdf_text(raw_bytes)
    for encoding in ("utf-8", "utf-16", "latin-1"):
        try:
            return raw_bytes.decode(encoding)
        except UnicodeDecodeError:
            continue
        return raw_bytes.decode("utf-8", errors="ignore")


def _extract_docx_text(raw_bytes: bytes) -> str:
    """Parse word/document.xml inside a DOCX archive."""
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
        if "word/document.xml" not in zf.namelist():
            raise ValueError("Invalid DOCX file: missing word/document.xml")
        xml_bytes = zf.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    paragraphs: list[str] = []
    for para in root.iter():
        if para.tag.endswith("}p"):
            texts = [node.text for node in para.iter() if node.tag.endswith("}t") and node.text]
            line = "".join(texts).strip()
            if line:
                paragraphs.append(line)
    return "\n".join(paragraphs)


def _extract_pdf_text(raw_bytes: bytes) -> str:
    """Best-effort stdlib PDF text extraction from uncompressed and FlateDecode streams."""
    chunks: list[str] = []

    def _collect_pdf_operators(data: bytes) -> None:
        text = data.decode("latin-1", errors="ignore")
        for match in re.finditer(r"\(([^()\\]*(?:\\.[^()\\]*)*)\)\s*(?:Tj|'|\"|\])", text):
            token = match.group(1)
            token = (
                token.replace(r"\(", "(")
                .replace(r"\)", ")")
                .replace(r"\\", "\\")
                .replace(r"\n", "\n")
                .replace(r"\r", " ")
            )
            if token.strip():
                chunks.append(token)
        for arr_match in re.finditer(r"\[(.*?)\]\s*TJ", text, re.S):
            parts = re.findall(r"\(([^()\\]*(?:\\.[^()\\]*)*)\)", arr_match.group(1))
            joined = "".join(
            p.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")
                for p in parts
            ).strip()
            if joined:
                chunks.append(joined)

    _collect_pdf_operators(raw_bytes)

    for stream_match in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", raw_bytes, re.S):
        stream_data = stream_match.group(1)
        for wbits in (zlib.MAX_WBITS, -zlib.MAX_WBITS):
            try:
                decompressed = zlib.decompress(stream_data, wbits)
                _collect_pdf_operators(decompressed)
                break
            except zlib.error:
                continue

    extracted = " ".join(chunks)
    extracted = re.sub(r"\s{2,}", "\n", extracted).strip()
    if len(extracted) < 30:
        ascii_runs = re.findall(rb"[A-Za-z0-9@.,:/+\-\n ]{5,}", raw_bytes)
        fallback = "\n".join(r.decode("ascii", errors="ignore").strip() for r in ascii_runs)
        if len(fallback) > len(extracted):
            return fallback
    return extracted


def _alias_pattern(alias: str) -> re.Pattern[str]:
    """Create a token-boundary regex that avoids false matches inside words."""
    escaped = re.escape(alias)
    return re.compile(rf"(?<![A-Za-z0-9_]){escaped}(?![A-Za-z0-9_])", re.I)


_COMPILED_ALIASES: list[tuple[str, str, re.Pattern[str]]] = [
    (alias, canonical, _alias_pattern(alias))
    for alias, canonical in sorted(ALIAS_TO_SKILL.items(), key=lambda kv: len(kv[0]), reverse=True)
]


def parse_resume(resume_text: str) -> dict[str, Any]:
    """Extract skills, sections, impact signals, projects, and ATS score from resume text."""
    text = (resume_text or "").strip()
    if not text:
        return {
            "word_count": 0,
            "detected_skills": {},
            "sections_found": [],
            "missing_sections": list(SECTION_PATTERNS.keys()),
            "quantified_metrics": [],
            "action_verbs_found": [],
            "links": {"email": False, "github": False, "linkedin": False},
            "gpa": None,
            "project_count": 0,
            "experience_signals": 0,
            "ats_score": 0,
            "ats_breakdown": {},
            "recommendations": ["Paste or upload your resume text to unlock ATS diagnostics and skill extraction."],
        }

    skill_mentions: dict[str, int] = {}
    for alias, canonical, pattern in _COMPILED_ALIASES:
        if alias == "go":
            matches = re.findall(r"(?<![A-Za-z0-9_])Go(?![A-Za-z0-9_])", text)
        elif alias == "py":
            matches = re.findall(r"(?<![A-Za-z0-9_])\.?py(?![A-Za-z0-9_])", text)
        else:
            matches = pattern.findall(text)
        if matches:
            skill_mentions[canonical] = skill_mentions.get(canonical, 0) + len(matches)

    detected_skills: dict[str, dict[str, Any]] = {}
    for skill, count in sorted(skill_mentions.items()):
        inferred_level = 4 if count >= 4 else (3 if count >= 2 else 2)
        detected_skills[skill] = {
            "skill": skill,
            "category": SKILL_CATALOG[skill]["category"],
            "mentions": count,
            "inferred_level": inferred_level,
        }

    sections_found = [name for name, pat in SECTION_PATTERNS.items() if pat.search(text)]
    missing_sections = [name for name in SECTION_PATTERNS if name not in sections_found]

    quantified_metrics = re.findall(
        r"\b\d+(?:\.\d+)?\s*(?:%|x\b|ms\b|s\b|k\+?|m\b|million\b|\+|users\b|requests\b|rows\b|hrs\b|hours\b)",
        text,
        flags=re.I,
    )

    words = set(re.findall(r"[a-zA-Z]+", text.lower()))
    action_verbs_found = sorted(words.intersection(ACTION_VERBS))

    has_email = bool(re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text))
    has_github = bool(re.search(r"github\.com|gitlab\.com", text, re.I))
    has_linkedin = bool(re.search(r"linkedin\.com", text, re.I))
    gpa_match = re.search(r"(?:cgpa|gpa)\s*[:\-]?\s*(\d(?:\.\d{1,2})?)(?:\s*/\s*(?:10|4(?:\.0)?))?", text, re.I)
    gpa = gpa_match.group(0) if gpa_match else None

    bullet_lines = [line.strip() for line in text.splitlines() if re.match(r"^\s*[-*•\d]+[.)]?\s+", line)]
    project_headers = re.findall(r"(?:^|\n)\s*\d+\.\s+[A-Z][^\n]{3,}", text)
    project_count = max(len(project_headers), 1 if "projects" in sections_found else 0)
    experience_signals = len(re.findall(r"\b(intern|internship|engineer|developer|researcher|assistant)\b", text, re.I))

    word_count = len(text.split())

    section_score = min(25, round(len(sections_found) / len(SECTION_PATTERNS) * 25))
    skill_score = min(25, len(detected_skills) * 3)
    impact_score = min(25, len(quantified_metrics) * 5 + min(10, len(action_verbs_found) * 2))
    completeness_score = (
        (5 if has_email else 0)
        + (5 if has_github else 0)
        + (5 if project_count >= 2 else (2 if project_count == 1 else 0))
        + (10 if 180 <= word_count <= 750 else (5 if word_count >= 90 else 2))
    )
    ats_score = min(100, section_score + skill_score + impact_score + completeness_score)

    recommendations: list[str] = []
    if len(quantified_metrics) < 3:
        recommendations.append(
            "Add quantified metrics to at least 3 bullet points (e.g., latency reduced by 40%, served 500+ users, improved F1 to 0.91)."
        )
    if len(action_verbs_found) < 5:
        recommendations.append(
            "Start experience and project bullets with strong engineering verbs like Architected, Optimized, Implemented, Automated, or Scaled."
        )
    if not has_github:
        recommendations.append("Include a clickable GitHub or portfolio link showcasing live code and README documentation.")
    if not has_linkedin:
        recommendations.append("Add your LinkedIn profile URL in the header for recruiter verification.")
    if "projects" in missing_sections or project_count < 2:
        recommendations.append("Feature 2-3 high-signal technical projects with explicit tech stacks and measurable outcomes.")
    if "experience" in missing_sections:
        recommendations.append("Include internships, open-source contributions, or research/TA experience under an Experience section.")
    if word_count < 180:
        recommendations.append("Your resume is concise (<180 words); expand project architecture decisions and technical trade-offs.")
    elif word_count > 800:
        recommendations.append("Trim resume length toward a crisp 1-page format (350-650 words) for student/new-grad screening.")
    if not recommendations:
        recommendations.append("Strong resume structure and impact signals! Focus next on tailoring keywords to your target role's critical gaps.")

    return {
        "word_count": word_count,
        "bullet_count": len(bullet_lines),
        "detected_skills": detected_skills,
        "sections_found": sections_found,
        "missing_sections": missing_sections,
        "quantified_metrics": quantified_metrics[:10],
        "action_verbs_found": action_verbs_found[:12],
        "links": {"email": has_email, "github": has_github, "linkedin": has_linkedin},
        "gpa": gpa,
        "project_count": project_count,
        "experience_signals": experience_signals,
        "ats_score": ats_score,
        "ats_breakdown": {
            "sections": section_score,
            "skills_density": skill_score,
            "impact_and_verbs": impact_score,
            "completeness": completeness_score,
        },
        "recommendations": recommendations,
    }
from __future__ import annotations

import math
from typing import Any

from parser import parse_resume
from taxonomy import (
    COMPANY_TIERS,
    ROLE_BENCHMARKS,
    SKILL_CATALOG,
    SKILL_CATEGORIES,
)

IMPORTANCE_MULTIPLIER = {
    "critical": 1.6,
    "core": 1.2,
    "differentiator": 0.85,
}

LEVEL_LABELS = {
    0: "Not Started",
    1: "Beginner",
    2: "Working",
    3: "Proficient",
    4: "Advanced",
    5: "Expert",
}


def merge_student_skills(
    resume_analysis: dict[str, Any],
    manual_skills: dict[str, int] | None = None,
) -> dict[str, int]:
    """Combine resume-detected skills with explicit student skill ratings (1-5)."""
    merged: dict[str, int] = {}
    for skill, info in (resume_analysis.get("detected_skills") or {}).items():
        if skill in SKILL_CATALOG:
            merged[skill] = max(1, min(5, int(info.get("inferred_level", 2))))
    for skill, level in (manual_skills or {}).items():
        if skill in SKILL_CATALOG:
            lvl = int(level)
            if lvl <= 0:
                merged.pop(skill, None)
            else:
                merged[skill] = max(1, min(5, lvl))
    return merged


def compute_role_fit_matrix(
    student_skills: dict[str, int],
    interests: list[str],
    company_tier: str,
) -> list[dict[str, Any]]:
    """Score the student's current profile against every role benchmark."""
    tier = COMPANY_TIERS.get(company_tier, COMPANY_TIERS["enterprise"])
    level_boost = tier["level_boost"]
    interest_set = set(interests or [])
    results: list[dict[str, Any]] = []

    for role_id, role in ROLE_BENCHMARKS.items():
        total_weight = 0.0
        earned_weight = 0.0
        matched_count = 0
        req_skills = role["required_skills"]

        for skill, spec in req_skills.items():
            weight = spec["weight"]
            target = min(5, spec["target_level"] + level_boost)
            current = student_skills.get(skill, 0)
            total_weight += weight
            if current > 0:
                matched_count += 1
            ratio = min(1.0, current / max(1, target))
            earned_weight += weight * ratio

        skill_fit = (earned_weight / total_weight * 100.0) if total_weight else 0.0
        affinities = set(role.get("interest_affinities", []))
        if interest_set and affinities:
            overlap = len(interest_set.intersection(affinities))
            interest_fit = min(100.0, (overlap / max(1, min(len(interest_set), len(affinities)))) * 100.0)
        else:
            interest_fit = 50.0

        overall_fit = round(skill_fit * 0.78 + interest_fit * 0.22)
        results.append({
            "role_id": role_id,
            "title": role["title"],
            "tagline": role["tagline"],
            "overall_fit": overall_fit,
            "skill_fit": round(skill_fit),
            "interest_fit": round(interest_fit),
            "matched_skills": matched_count,
            "total_required": len(req_skills),
        })

    results.sort(key=lambda r: r["overall_fit"], reverse=True)
    return results


def compute_skill_gap_analysis(
    student_skills: dict[str, int],
    target_role_id: str,
    company_tier: str,
) -> dict[str, Any]:
    """Compare student skills against the target role & company tier benchmark."""
    role = ROLE_BENCHMARKS.get(target_role_id, ROLE_BENCHMARKS["sde"])
    tier = COMPANY_TIERS.get(company_tier, COMPANY_TIERS["enterprise"])
    level_boost = tier["level_boost"]

    items: list[dict[str, Any]] = []
    strong_skills: list[dict[str, Any]] = []
    level_up_skills: list[dict[str, Any]] = []
    missing_critical: list[dict[str, Any]] = []
    missing_core: list[dict[str, Any]] = []
    missing_differentiators: list[dict[str, Any]] = []

    total_weight = 0.0
    achieved_weight = 0.0
    critical_total = 0
    critical_met = 0
    total_hours_to_close = 0

    for skill, spec in role["required_skills"].items():
        catalog_meta = SKILL_CATALOG[skill]
        target_level = min(5, spec["target_level"] + level_boost)
        current_level = student_skills.get(skill, 0)
        importance = spec["importance"]
        weight = spec["weight"]
        gap_levels = max(0, target_level - current_level)
        est_hours = gap_levels * catalog_meta["hours_per_level"]
        priority_score = round(weight * gap_levels * IMPORTANCE_MULTIPLIER[importance], 1)

        total_weight += weight
        achieved_weight += weight * min(1.0, current_level / max(1, target_level))

        if importance == "critical":
            critical_total += 1
            if current_level >= max(2, target_level - 1):
                critical_met += 1

        if gap_levels == 0:
            status = "strong"
        elif current_level > 0:
            status = "level_up"
        elif importance == "critical":
            status = "critical_gap"
        elif importance == "core":
            status = "core_gap"
        else:
            status = "differentiator_gap"

        entry = {
            "skill": skill,
            "category": catalog_meta["category"],
            "importance": importance,
            "weight": weight,
            "current_level": current_level,
            "current_label": LEVEL_LABELS[current_level],
            "target_level": target_level,
            "target_label": LEVEL_LABELS[target_level],
            "gap_levels": gap_levels,
            "status": status,
            "estimated_hours": est_hours,
            "priority_score": priority_score,
            "resources": catalog_meta["resources"],
        }
        items.append(entry)
        total_hours_to_close += est_hours

        if status == "strong":
            strong_skills.append(entry)
        elif status == "level_up":
            level_up_skills.append(entry)
        elif status == "critical_gap":
            missing_critical.append(entry)
        elif status == "core_gap":
            missing_core.append(entry)
        else:
            missing_differentiators.append(entry)

    prioritized_gaps = sorted(
        [i for i in items if i["gap_levels"] > 0],
        key=lambda x: x["priority_score"],
        reverse=True,
    )

    radar_categories = [c for c in SKILL_CATEGORIES if c != "Soft & Product"]
    radar_axes: list[dict[str, Any]] = []
    for cat in radar_categories:
        cat_reqs = [i for i in items if i["category"] == cat]
        if cat_reqs:
            target_sum = sum(i["target_level"] * i["weight"] for i in cat_reqs)
            current_sum = sum(min(i["current_level"], i["target_level"]) * i["weight"] for i in cat_reqs)
            student_pct = round((current_sum / target_sum) * 100) if target_sum else 0
            benchmark_pct = 100
        else:
            cat_skills = [s for s, m in SKILL_CATALOG.items() if m["category"] == cat]
            owned = [student_skills.get(s, 0) for s in cat_skills if student_skills.get(s, 0) > 0]
            student_pct = min(100, round((sum(owned) / max(1, len(owned) * 4)) * 100)) if owned else 15
            benchmark_pct = 45
        radar_axes.append({
            "axis": cat,
            "student": student_pct,
            "benchmark": benchmark_pct,
        })

    coverage_pct = round((achieved_weight / total_weight) * 100) if total_weight else 0
    critical_pct = round((critical_met / critical_total) * 100) if critical_total else 100

    return {
        "role_id": role["id"],
        "role_title": role["title"],
        "company_tier": tier["label"],
        "coverage_pct": coverage_pct,
        "critical_satisfaction_pct": critical_pct,
        "total_hours_to_close": total_hours_to_close,
        "all_items": items,
        "prioritized_gaps": prioritized_gaps,
        "strong_skills": strong_skills,
        "level_up_skills": level_up_skills,
        "missing_critical": missing_critical,
        "missing_core": missing_core,
        "missing_differentiators": missing_differentiators,
        "radar_axes": radar_axes,
    }


def generate_capstone_projects(
    target_role_id: str,
    prioritized_gaps: list[dict[str, Any]],
    interests: list[str],
    student_skills: dict[str, int],
) -> list[dict[str, Any]]:
    """Generate 3 tailored capstone project blueprints bridging skill gaps and interests."""
    role = ROLE_BENCHMARKS.get(target_role_id, ROLE_BENCHMARKS["sde"])
    top_gap_names = [g["skill"] for g in prioritized_gaps[:4]]
    top_strengths = [s for s, lvl in sorted(student_skills.items(), key=lambda x: x[1], reverse=True) if lvl >= 3][:3]
    primary_interest = interests[0] if interests else role["title"]

    blueprints = [
        {
            "id": "cap-1",
            "title": f"Production {role['title'].split('(')[0].strip()} Platform for {primary_interest}",
            "why_it_fits": (
                f"Bridges your top placement gaps ({', '.join(top_gap_names[:2]) or 'System Architecture'}) "
                f"while leveraging your existing strengths ({', '.join(top_strengths[:2]) or 'Core Coding'})."
            ),
            "target_skills": (top_gap_names[:3] + top_strengths[:2])[:5],
            "milestones": [
                "Design clean system architecture diagram, data schema, and API contract.",
                "Implement core service with automated unit/integration tests and error handling.",
                "Containerize, benchmark p95 latency/throughput, and publish reproducible README.",
            ],
            "resume_bullet_template": (
                f"Architected a production-ready {primary_interest} service using "
                f"{', '.join((top_gap_names[:2] + top_strengths[:1])[:3])}, achieving <120ms p95 latency "
                f"and 90%+ automated test coverage."
            ),
        },
        {
            "id": "cap-2",
            "title": f"Scalable Assessment & Telemetry Engine ({role['system_design_topics'][0].split('(')[0].strip()})",
            "why_it_fits": "Directly demonstrates system design & engineering rigor in technical interviews.",
            "target_skills": (
                [g["skill"] for g in prioritized_gaps[1:4]]
                + ["System Design", "Testing & QA"]
            )[:4],
            "milestones": [
                "Implement core workflow with caching/indexing or asynchronous job processing.",
                "Add observability metrics, structured logging, and load-test scripts.",
                "Document architecture trade-offs and failure-recovery strategy for interviews.",
            ],
            "resume_bullet_template": (
                f"Engineered a fault-tolerant {role['system_design_topics'][0].split('(')[0].lower()} module "
                f"handling 1,000+ simulated concurrent requests/sec with automated CI verification."
            ),
        },
        {
            "id": "cap-3",
            "title": "Open-Source / Automated Tooling Accelerator",
            "why_it_fits": "Signals initiative, clean code hygiene, and practical problem-solving to hiring managers.",
            "target_skills": (top_gap_names[2:5] or ["Git & GitHub", "CI/CD & Linux", "Docker & Containers"]),
            "milestones": [
                "Pick a real workflow bottleneck (CLI tool, evaluation harness, or benchmark suite).",
                "Ship v1.0 with GitHub Actions CI, clear docs, and reproducible demo dataset.",
            ],
            "resume_bullet_template": (
                "Published an open-source developer toolkit with automated CI/CD checks, cutting manual setup "
                "time by 60% across test workflows."
            ),
        },
    ]
    return blueprints


def generate_roadmap(
    target_role_id: str,
    company_tier: str,
    timeline_weeks: int,
    weekly_hours: int,
    gap_analysis: dict[str, Any],
    interests: list[str],
    student_skills: dict[str, int],
) -> dict[str, Any]:
    """Generate a personalized week-by-week career & placement roadmap."""
    role = ROLE_BENCHMARKS.get(target_role_id, ROLE_BENCHMARKS["sde"])
    tier = COMPANY_TIERS.get(company_tier, COMPANY_TIERS["enterprise"])
    weeks = max(4, min(24, int(timeline_weeks)))
    hours_per_week = max(5, min(40, int(weekly_hours)))
    total_budget_hours = weeks * hours_per_week

    prioritized_gaps = gap_analysis["prioritized_gaps"]
    dsa_topics = role.get("dsa_topics", [])
    design_topics = role.get("system_design_topics", [])

    p1_end = max(1, round(weeks * 0.30))
    p2_end = max(p1_end + 1, round(weeks * 0.65))
    p3_end = max(p2_end + 1, round(weeks * 0.85))
    if p3_end >= weeks:
        p3_end = max(p2_end, weeks - 1)

    phases = [
        {"phase": 1, "name": "Foundations & Critical Skill Gaps", "weeks": f"Weeks 1-{p1_end}"},
        {"phase": 2, "name": "Applied Stack & Capstone Engineering", "weeks": f"Weeks {p1_end + 1}-{p2_end}"},
        {"phase": 3, "name": "System Design, Optimization & Resume Polish", "weeks": f"Weeks {p2_end + 1}-{p3_end}"},
        {"phase": 4, "name": "Placement Sprint & Mock Interview Loops", "weeks": f"Weeks {p3_end + 1}-{weeks}"},
    ]

    milestones: list[dict[str, Any]] = []
    gap_pool = prioritized_gaps if prioritized_gaps else gap_analysis["all_items"][:4]

    for w in range(1, weeks + 1):
        if w <= p1_end:
            phase_num = 1
            phase_name = phases[0]["name"]
            focus_gap = gap_pool[(w - 1) % len(gap_pool)]
            dsa_item = dsa_topics[(w - 1) % len(dsa_topics)] if dsa_topics else {"topic": "Core Coding Drills", "target_problems": 10}
            title = f"Close Critical Gap: {focus_gap['skill']}"
            tasks = [
                f"Study {focus_gap['skill']} core concepts to move from {focus_gap['current_label']} toward {focus_gap['target_label']}.",
                f"Solve 8-12 targeted problems on {dsa_item['topic']}.",
                f"Build a focused mini-lab or code snippet demonstrating {focus_gap['skill']} in practice.",
            ]
            deliverable = f"Verified mini-lab in {focus_gap['skill']} + {dsa_item['topic']} notes"
            resources = focus_gap.get("resources", [])
            focus_skills = [focus_gap["skill"], "Data Structures & Algorithms"]
        elif w <= p2_end:
            phase_num = 2
            phase_name = phases[1]["name"]
            idx = w - p1_end - 1
            secondary_gap = gap_pool[min(len(gap_pool) - 1, (idx + 1) % len(gap_pool))]
            dsa_item = dsa_topics[w % len(dsa_topics)] if dsa_topics else {"topic": "Timed Coding", "target_problems": 10}
            title = f"Capstone Build & {secondary_gap['skill']} Integration"
            tasks = [
                f"Integrate {secondary_gap['skill']} into your flagship {role['title']} capstone project.",
                f"Practice 10 timed medium problems in {dsa_item['topic']}.",
                "Write automated tests and document architectural decisions in your GitHub README.",
            ]
            deliverable = f"Working capstone PR incorporating {secondary_gap['skill']}"
            resources = secondary_gap.get("resources", [])
            focus_skills = [secondary_gap["skill"], "Testing & QA"]
        elif w <= p3_end:
            phase_num = 3
            phase_name = phases[2]["name"]
            design_topic = design_topics[(w - p2_end - 1) % len(design_topics)] if design_topics else "Core Architecture"
            title = f"Design Deep Dive: {design_topic.split('(')[0].strip()}"
            tasks = [
                f"Whiteboard & write a 1-page architecture doc for: {design_topic}.",
                "Quantify impact metrics on all resume project bullets (latency, accuracy, scale, users).",
                "Run 2 timed 45-minute coding simulations under interview conditions.",
            ]
            deliverable = f"Architecture brief for {design_topic.split('(')[0].strip()} + updated resume"
            resources = SKILL_CATALOG["System Design"]["resources"]
            focus_skills = ["System Design", "Communication & Leadership"]
        else:
            phase_num = 4
            phase_name = phases[3]["name"]
            title = "Full Interview Loop Simulation & Applications"
            tasks = [
                f"Complete 2 full mock rounds tailored for {tier['label']} ({role['title']}).",
                "Review weak DSA patterns & refine 5 STAR behavioral stories from your resume.",
                "Submit targeted applications with tailored resume keywords and referral outreach.",
            ]
            deliverable = "2 scored mock interviews + 5 polished STAR stories"
            resources = SKILL_CATALOG["Communication & Leadership"]["resources"]
            focus_skills = ["Data Structures & Algorithms", "Communication & Leadership"]

        milestones.append({
            "id": f"week-{w}",
            "week": w,
            "phase": phase_num,
            "phase_name": phase_name,
            "title": title,
            "focus_skills": list(dict.fromkeys(focus_skills)),
            "tasks": tasks,
            "deliverable": deliverable,
            "estimated_hours": hours_per_week,
            "resources": resources,
        })

    capstones = generate_capstone_projects(target_role_id, prioritized_gaps, interests, student_skills)

    return {
        "timeline_weeks": weeks,
        "weekly_hours": hours_per_week,
        "total_planned_hours": total_budget_hours,
        "estimated_gap_hours": gap_analysis["total_hours_to_close"],
        "pacing_status": (
        "Comfortable Pace"
            if total_budget_hours >= gap_analysis["total_hours_to_close"] * 1.15
            else ("Balanced Sprint" if total_budget_hours >= gap_analysis["total_hours_to_close"] * 0.75 else "High-Intensity Focus Needed")
        ),
        "phases": phases,
        "milestones": milestones,
        "capstones": capstones,
    }


def generate_interview_plan(
    target_role_id: str,
    company_tier: str,
    timeline_weeks: int,
    weekly_hours: int,
    gap_analysis: dict[str, Any],
    resume_analysis: dict[str, Any],
) -> dict[str, Any]:
    """Build a tailored interview loop strategy, DSA sheet, design topics, and question bank."""
    role = ROLE_BENCHMARKS.get(target_role_id, ROLE_BENCHMARKS["sde"])
    tier = COMPANY_TIERS.get(company_tier, COMPANY_TIERS["enterprise"])
    weeks = max(4, min(24, int(timeline_weeks)))

    loop_breakdown = [
        {
            "round": "Coding & Problem Solving (OA / DSA)",
            "weight_pct": round(tier["dsa_weight"] * 100),
            "weekly_hours": round(weekly_hours * tier["dsa_weight"], 1),
            "focus": f"Timed coding & pattern mastery for {role['title']}",
        },
        {
            "round": "System / Architecture Design",
            "weight_pct": round(tier["design_weight"] * 100),
            "weekly_hours": round(weekly_hours * tier["design_weight"], 1),
            "focus": "Scalability, trade-offs, data modeling, and failure handling",
        },
        {
            "round": "Domain & Stack Deep Dive",
            "weight_pct": round(tier["domain_weight"] * 100),
            "weekly_hours": round(weekly_hours * tier["domain_weight"], 1),
            "focus": f"Hands-on depth in {', '.join([g['skill'] for g in gap_analysis['prioritized_gaps'][:3]]) or role['title']}",
        },
        {
            "round": "Behavioral & Resume Walkthrough",
            "weight_pct": round(tier["behavioral_weight"] * 100),
            "weekly_hours": round(weekly_hours * tier["behavioral_weight"], 1),
            "focus": "STAR storytelling, ownership, conflict resolution, and project metrics",
        },
    ]

    scale_factor = min(1.2, max(0.5, weeks / 12.0))
    dsa_plan = [
        {
            "topic": item["topic"],
            "priority": item["priority"],
            "target_problems": max(6, round(item["target_problems"] * scale_factor)),
        }
        for item in role.get("dsa_topics", [])
    ]

    questions = list(role.get("interview_questions", []))
    for gap in gap_analysis["prioritized_gaps"][:2]:
        questions.append({
            "id": f"gap-{gap['skill'].lower().replace(' ', '-')[:14]}",
            "round": f"Gap Drill: {gap['skill']}",
            "difficulty": "Medium",
            "question": f"Walk through a real-world failure mode or performance bottleneck you'd diagnose when working with {gap['skill']} in production.",
            "hints": [
                f"Anchor your answer in concrete {gap['skill']} internals and measurable metrics.",
                "Explain trade-offs between two valid engineering approaches.",
            ],
            "rubric": [
                f"Demonstrates practical {gap['skill']} fluency",
                "Identifies bottlenecks & trade-offs",
                "Clear monitoring / verification plan",
            ],
        })

    has_exp = resume_analysis.get("experience_signals", 0) > 0
    star_prompts = [
        {
            "id": "star-1",
            "theme": "Technical Ownership & Ambiguity",
            "prompt": (
                "Tell me about the most challenging bug or architectural bottleneck in your internship or flagship project. How did you isolate and fix it?"
                if has_exp
                else "Tell me about a time your project hit an unexpected technical roadblock. How did you debug it and ship on time?"
            ),
            "star_tips": "Quantify the before/after impact (latency, errors, hours saved) in the Result.",
        },
        {
            "id": "star-2",
            "theme": "Collaboration & Trade-offs",
            "prompt": "Describe a disagreement with a teammate over a technical or product decision. How did you reach alignment?",
            "star_tips": "Show empathy, data-driven comparison, and commitment once decided.",
        },
        {
            "id": "star-3",
            "theme": "Learning Velocity",
            "prompt": f"Share an example where you had to learn a new stack rapidly to deliver for {role['title']} work.",
            "star_tips": "Connect how you systematically structured learning and shipped a verified outcome.",
        },
    ]

    return {
        "company_tier": tier["label"],
        "tier_strategy": tier["description"],
        "loop_breakdown": loop_breakdown,
        "dsa_plan": dsa_plan,
        "total_target_problems": sum(d["target_problems"] for d in dsa_plan),
        "system_design_topics": role.get("system_design_topics", []),
        "practice_questions": questions,
        "star_prompts": star_prompts,
    }


def build_full_intelligence_report(profile: dict[str, Any]) -> dict[str, Any]:
    """Run the complete career & placement intelligence pipeline for a student profile."""
    resume_text = profile.get("resume_text", "")
    resume_analysis = parse_resume(resume_text)
    manual_skills = profile.get("manual_skills") or {}
    merged_skills = merge_student_skills(resume_analysis, manual_skills)

    target_role_id = profile.get("target_role") or "sde"
    if target_role_id not in ROLE_BENCHMARKS:
            target_role_id = "sde"

    company_tier = profile.get("company_tier") or "enterprise"
    if company_tier not in COMPANY_TIERS:
        company_tier = "enterprise"

    interests = profile.get("interests") or []
    timeline_weeks = max(4, min(24, int(profile.get("timeline_weeks") or 12)))
    weekly_hours = max(5, min(40, int(profile.get("weekly_hours") or 15)))

    role_fit_matrix = compute_role_fit_matrix(merged_skills, interests, company_tier)
    gap_analysis = compute_skill_gap_analysis(merged_skills, target_role_id, company_tier)
    roadmap = generate_roadmap(
        target_role_id,
        company_tier,
        timeline_weeks,
        weekly_hours,
        gap_analysis,
        interests,
        merged_skills,
    )
    interview_plan = generate_interview_plan(
        target_role_id,
        company_tier,
        timeline_weeks,
        weekly_hours,
        gap_analysis,
        resume_analysis,
    )

    project_signal = min(100, resume_analysis["project_count"] * 30 + resume_analysis["experience_signals"] * 25)
    readiness_index = round(
        gap_analysis["coverage_pct"] * 0.45
        + gap_analysis["critical_satisfaction_pct"] * 0.20
        + resume_analysis["ats_score"] * 0.20
        + project_signal * 0.15
    )

    if readiness_index >= 80:
        readiness_band = "Interview-Ready"
    elif readiness_index >= 60:
        readiness_band = "Strong Momentum"
    elif readiness_index >= 40:
        readiness_band = "Foundation Building"
    else:
        readiness_band = "Early Launchpad"

    target_role_fit = next((r for r in role_fit_matrix if r["role_id"] == target_role_id), role_fit_matrix[0])

    return {
        "summary": {
            "student_name": profile.get("name") or "Student",
            "degree": profile.get("degree") or "",
            "career_goal": profile.get("career_goal") or "",
            "target_role_id": target_role_id,
            "target_role_title": ROLE_BENCHMARKS[target_role_id]["title"],
            "company_tier": company_tier,
            "company_tier_label": COMPANY_TIERS[company_tier]["label"],
            "readiness_index": readiness_index,
            "readiness_band": readiness_band,
            "target_role_fit": target_role_fit["overall_fit"],
            "ats_score": resume_analysis["ats_score"],
            "skills_detected_count": len(merged_skills),
            "critical_gaps_count": len(gap_analysis["missing_critical"]),
            "total_gaps_count": len(gap_analysis["prioritized_gaps"]),
        },
        "merged_skills": merged_skills,
        "resume_analysis": resume_analysis,
        "role_fit_matrix": role_fit_matrix,
        "gap_analysis": gap_analysis,
        "roadmap": roadmap,
        "interview_plan": interview_plan,
    }
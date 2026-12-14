    (() => {
      "use strict";

      const state = {
        taxonomy: null,
        profile: null,
        report: null,
        progress: {},
        interviewPractice: {},
        llmSettings: null,
        activeView: "overview",
        gapFilter: "all",
        gapSearch: "",
        roadmapPhase: "all",
        selectedQuestionId: null,
        manualSkillsDraft: {},
        interestsDraft: [],
        dirty: false,
        timerSeconds: 0,
        timerHandle: null,
      };

      const VIEW_META = {
        overview: {
          title: "Intelligence Overview",
          subtitle: "Real-time synthesis of your resume, skill readiness, and placement strategy.",
        },
        profile: {
          title: "Resume & Profile Lab",
          subtitle: "Ingest your resume, calibrate verified skills, and set your career target.",
        },
        gaps: {
          title: "Skill-Gap Matrix",
          subtitle: "Prioritized comparison against your target role and company tier.",
        },
        roadmap: {
          title: "Career Roadmap",
          subtitle: "Week-by-week adaptive execution plan and tailored capstone projects.",
        },
        interview: {
          title: "Interview Prep Studio",
          subtitle: "Targeted DSA sheets, design topics, and interactive mock practice.",
        },
      };

      const LEVEL_NAMES = {
        1: "Beginner",
        2: "Working",
        3: "Proficient",
        4: "Advanced",
        5: "Expert",
      };

      const $ = (id) => document.getElementById(id);

      function esc(str) {
        return String(str ?? "")
          .replace(/&/g, "&amp;")
          .replace(/</g, "&lt;")
          .replace(/>/g, "&gt;")
          .replace(/"/g, "&quot;")
          .replace(/'/g, "&#39;");
      }

      function showToast(message, isError = false) {
        const el = $("toastBanner");
        el.textContent = message;
        el.className = isError ? "toast error" : "toast";
        clearTimeout(showToast._timer);
        showToast._timer = setTimeout(() => {
          el.classList.add("hidden");
        }, 3600);
      }

      function setDirty(isDirty) {
        state.dirty = isDirty;
        const banner = $("unsavedBanner");
        if (banner) {
          banner.classList.toggle("hidden", !isDirty);
        }
      }

      async function api(url, options = {}) {
        const res = await fetch(url, {
          headers: { "Content-Type": "application/json", ...(options.headers || {}) },
          ...options,
        });
        const data = await res.json();
        if (!res.ok) {
          throw new Error(data.error || `Request failed (${res.status})`);
        }
        return data;
      }

      function applyTheme(theme) {
        const isDark = theme === "dark";
        document.documentElement.setAttribute("data-theme", isDark ? "dark" : "light");
        $("themeToggleBtn").textContent = isDark ? "☀ Light Mode" : "🌙 Dark Mode";
        try {
          localStorage.setItem("careerpulse_theme", theme);
        } catch (_) {
          /* ignore storage errors */
        }
      }

      function initTheme() {
        let saved = "light";
        try {
          saved = localStorage.getItem("careerpulse_theme") || "light";
        } catch (_) {
          saved = "light";
        }
        applyTheme(saved);
      }

      function switchView(viewId) {
        state.activeView = viewId;
        document.querySelectorAll(".nav-item").forEach((btn) => {
          btn.classList.toggle("active", btn.dataset.view === viewId);
        });
        document.querySelectorAll(".view").forEach((sec) => {
          sec.classList.toggle("active", sec.id === `view-${viewId}`);
        });
        const meta = VIEW_META[viewId] || VIEW_META.overview;
        $("viewTitle").textContent = meta.title;
        $("viewSubtitle").textContent = meta.subtitle;
        window.scrollTo({ top: 0, behavior: "smooth" });
      }

      function renderGaugeSvg(score, color = "#059669") {
        const radius = 26;
        const circ = 2 * Math.PI * radius;
        const clamped = Math.max(0, Math.min(100, Number(score) || 0));
        const offset = circ - (clamped / 100) * circ;
        return `
          <svg width="68" height="68" viewBox="0 0 68 68" aria-label="${clamped}%">
            <circle cx="34" cy="34" r="${radius}" fill="none" stroke="var(--surface-3)" stroke-width="6"></circle>
            <circle cx="34" cy="34" r="${radius}" fill="none" stroke="${color}" stroke-width="6"
              stroke-linecap="round" stroke-dasharray="${circ.toFixed(1)}" stroke-dashoffset="${offset.toFixed(1)}"
              transform="rotate(-90 34 34)"></circle>
            <text x="34" y="39" text-anchor="middle" fill="var(--text)" font-size="13.5" font-weight="800">${clamped}</text>
          </svg>
        `;
      }

      function renderRadarChart(axes) {
        if (!axes || !axes.length) return "<p class='muted'>No radar axes available.</p>";
        const size = 340;
        const cx = size / 2;
        const cy = size / 2;
        const maxR = 112;
        const n = axes.length;

        const pointAt = (idx, pct) => {
          const angle = (Math.PI * 2 * idx) / n - Math.PI / 2;
          const r = (Math.max(0, Math.min(100, pct)) / 100) * maxR;
          return [cx + r * Math.cos(angle), cy + r * Math.sin(angle)];
        };

        const ringPolygons = [25, 50, 75, 100]
          .map((pct) => {
            const pts = axes.map((_, i) => pointAt(i, pct).map((v) => v.toFixed(1)).join(",")).join(" ");
            return `<polygon points="${pts}" fill="none" stroke="var(--border)" stroke-width="1"/>`;
          })
          .join("");

        const axisLines = axes
          .map((a, i) => {
            const [x, y] = pointAt(i, 100);
            const [lx, ly] = pointAt(i, 123);
            const shortLabel = a.axis.replace(" & ", "/").replace("Frameworks/Stack", "Frameworks");
            return `
              <line x1="${cx}" y1="${cy}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}" stroke="var(--border)" stroke-width="1"/>
              <text x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" text-anchor="middle" dominant-baseline="middle"
                fill="var(--text-soft)" font-size="10.5" font-weight="650">${esc(shortLabel)}</text>
            `;
          })
          .join("");

        const benchPts = axes.map((a, i) => pointAt(i, a.benchmark).map((v) => v.toFixed(1)).join(",")).join(" ");
        const studPts = axes.map((a, i) => pointAt(i, a.student).map((v) => v.toFixed(1)).join(",")).join(" ");

        return `
          <svg width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" role="img" aria-label="Skill Radar Chart">
            ${ringPolygons}
            ${axisLines}
            <polygon points="${benchPts}" fill="rgba(8,145,178,0.12)" stroke="#0891b2" stroke-width="2" stroke-dasharray="4 3"/>
            <polygon points="${studPts}" fill="rgba(79,70,229,0.26)" stroke="#4f46e5" stroke-width="2.5"/>
          </svg>
          <div class="radar-legend">
            <span><span class="legend-dot" style="background:#4f46e5"></span>Your Current Skills</span>
            <span><span class="legend-dot" style="background:#0891b2"></span>Role Benchmark</span>
          </div>
        `;
      }

      function renderNavBadges() {
        const { summary, roadmap, interview_plan } = state.report;
        const milestones = roadmap.milestones || [];
        const doneCount = milestones.filter((m) => state.progress[m.id]?.completed).length;
        const totalQ = (interview_plan.practice_questions || []).length + (interview_plan.star_prompts || []).length;
        const practicedQ = Object.keys(state.interviewPractice || {}).length;

        $("navReadyBadge").textContent = `${summary.readiness_index}%`;
        $("navAtsBadge").textContent = `${summary.ats_score}`;
        $("navGapsBadge").textContent = `${summary.total_gaps_count}`;
        $("navRoadmapBadge").textContent = `${doneCount}/${milestones.length}`;
        $("navInterviewBadge").textContent = `${practicedQ}/${totalQ}`;
      }

      function renderOverview() {
        const { summary, gap_analysis, role_fit_matrix, roadmap } = state.report;
        const p = state.profile;
        const readyColor = summary.readiness_index >= 75 ? "#059669" : summary.readiness_index >= 55 ? "#d97706" : "#e11d48";

        $("overviewHero").innerHTML = `
          <div>
            <h2>${esc(summary.student_name)} — ${esc(summary.target_role_title)}</h2>
            <div class="hero-meta">
              ${esc(p.degree || "Student Profile")} • <strong>${esc(summary.company_tier_label)}</strong> •
              ${roadmap.timeline_weeks}-week plan (${roadmap.weekly_hours} hrs/wk)
              ${summary.career_goal ? `<br/>Goal: ${esc(summary.career_goal)}` : ""}
            </div>
          </div>
          <div class="hero-actions">
            <button type="button" class="btn btn-sm btn-hero" data-jump-inline="profile">Edit My Resume &amp; Goals</button>
            <button type="button" class="btn btn-sm btn-hero-solid" data-jump-inline="roadmap">Start Weekly Plan →</button>
          </div>
        `;
        $("overviewHero").querySelectorAll("[data-jump-inline]").forEach((btn) => {
          btn.addEventListener("click", () => switchView(btn.dataset.jumpInline));
        });

        $("overviewKpis").innerHTML = `
          <div class="kpi-card">
            <div>
              <div class="kpi-label">Placement Readiness</div>
              <div class="kpi-value">${summary.readiness_index}<span style="font-size:0.9rem;color:var(--muted)">/100</span></div>
              <div class="kpi-sub">${esc(summary.readiness_band)}</div>
            </div>
            ${renderGaugeSvg(summary.readiness_index, readyColor)}
          </div>
          <div class="kpi-card">
            <div>
              <div class="kpi-label">Target Role Fit</div>
              <div class="kpi-value">${summary.target_role_fit}%</div>
              <div class="kpi-sub">${esc(summary.target_role_title)}</div>
            </div>
            ${renderGaugeSvg(summary.target_role_fit, "#4f46e5")}
          </div>
          <div class="kpi-card">
            <div>
              <div class="kpi-label">Resume ATS Score</div>
              <div class="kpi-value">${summary.ats_score}<span style="font-size:0.9rem;color:var(--muted)">/100</span></div>
              <div class="kpi-sub">${summary.skills_detected_count} skills verified</div>
            </div>
            ${renderGaugeSvg(summary.ats_score, "#0891b2")}
          </div>
          <div class="kpi-card">
            <div>
              <div class="kpi-label">Actionable Gaps</div>
              <div class="kpi-value">${summary.total_gaps_count}</div>
              <div class="kpi-sub">${summary.critical_gaps_count} critical missing • ${gap_analysis.total_hours_to_close}h est.</div>
            </div>
          </div>
        `;

        $("radarRoleBadge").textContent = `${summary.target_role_title} • ${summary.company_tier_label}`;
        $("radarChartContainer").innerHTML = renderRadarChart(gap_analysis.radar_axes);

        $("roleFitList").innerHTML = role_fit_matrix
          .slice(0, 6)
          .map((r) => {
            const isTarget = r.role_id === summary.target_role_id;
            return `
              <div class="fit-row fit-row-clickable" data-role-switch="${esc(r.role_id)}" title="Click to switch target role to ${esc(r.title)}">
                <div class="fit-row-top">
                  <span>${esc(r.title)} ${isTarget ? '<span class="badge badge-indigo">Target</span>' : ""}</span>
                  <strong>${r.overall_fit}%</strong>
                </div>
                <div class="progress-track">
                  <div class="progress-fill" style="width:${r.overall_fit}%"></div>
                </div>
              </div>
            `;
          })
          .join("");

        $("roleFitList")
          .querySelectorAll("[data-role-switch]")
          .forEach((row) => {
            row.addEventListener("click", async () => {
              const nextRole = row.dataset.roleSwitch;
              if (!nextRole || nextRole === state.profile.target_role) return;
              $("inputTargetRole").value = nextRole;
              await submitProfileUpdate({ ...state.profile, target_role: nextRole });
            });
          });

        const nextMilestone = (roadmap.milestones || []).find((m) => !state.progress[m.id]?.completed);
        $("nextFocusBox").innerHTML = nextMilestone
          ? `
            <div class="loop-item" style="border-left:4px solid var(--indigo)">
              <div class="fit-row-top">
                <strong>Next Milestone: Week ${nextMilestone.week}</strong>
                <span class="badge badge-indigo">Phase ${nextMilestone.phase}</span>
              </div>
              <div style="font-size:0.86rem;font-weight:600;margin-top:4px">${esc(nextMilestone.title)}</div>
              <div class="muted" style="font-size:0.79rem;margin-top:2px">Deliverable: ${esc(nextMilestone.deliverable)}</div>
            </div>
          `
          : `<div class="loop-item" style="border-left:4px solid var(--emerald)"><strong>All roadmap weeks complete!</strong> Focus on mock loops
          and applications.</div>`;

        const topGaps = gap_analysis.prioritized_gaps.slice(0, 3);
        $("overviewTopGaps").innerHTML = topGaps.length
          ? `<div class="fit-list">${topGaps
              .map(
                (g) => `
              <div class="loop-item">
                <div class="fit-row-top">
                  <strong>${esc(g.skill)}</strong>
                  <span class="badge ${g.status === "critical_gap" ? "badge-rose" : "badge-amber"}">${esc(g.importance.toUpperCase())}</span>
                </div>
                <div class="muted" style="font-size:0.79rem;margin-top:3px;">
                  ${esc(g.current_label)} (${g.current_level}/5) → ${esc(g.target_label)} (${g.target_level}/5) • ~${g.estimated_hours}h study
                </div>
              </div>`
              )
              .join("")}</div>`
          : `<div class="coach-box">Zero remaining skill gaps for your target role benchmark!</div>`;
      }

      function renderProfileLab() {
        const p = state.profile;
        const ra = state.report.resume_analysis;

        $("inputName").value = p.name || "";
        $("inputDegree").value = p.degree || "";
        $("inputTargetRole").value = p.target_role || "sde";
        $("inputCompanyTier").value = p.company_tier || "enterprise";
        $("inputTimeline").value = p.timeline_weeks || 12;
        $("timelineVal").textContent = p.timeline_weeks || 12;
        $("hoursVal").textContent = p.weekly_hours || 15;
        $("inputHours").value = p.weekly_hours || 15;
        $("inputGoal").value = p.career_goal || "";
        $("inputResumeText").value = p.resume_text || "";

        setDirty(false);
        renderInterestChips();
        renderResumeDiagnostics(ra);
        renderSkillCalibration();
      }

      function renderInterestChips() {
        const container = $("interestChips");
        container.innerHTML = (state.taxonomy.interests || [])
          .map((interest) => {
            const selected = state.interestsDraft.includes(interest);
            return `<button type="button" class="chip ${selected ? "selected" : ""}" data-interest="${esc(interest)}">${esc(interest)}</button>`;
          })
          .join("");

        container.querySelectorAll(".chip").forEach((btn) => {
          btn.addEventListener("click", () => {
            const val = btn.dataset.interest;
            if (state.interestsDraft.includes(val)) {
              state.interestsDraft = state.interestsDraft.filter((i) => i !== val);
            } else {
              state.interestsDraft = [...state.interestsDraft, val];
            }
            setDirty(true);
            renderInterestChips();
          });
        });
      }

      function renderResumeDiagnostics(ra) {
        const badgeClass = ra.ats_score >= 75 ? "badge-emerald" : ra.ats_score >= 55 ? "badge-amber" : "badge-rose";
        const bd = ra.ats_breakdown || { sections: 0, skills_density: 0, impact_and_verbs: 0, completeness: 0 };
        const miniBar = (label, val) => {
          const pct = Math.min(100, Math.round((val / 25) * 100));
          return `
            <div>
              <div class="fit-row-top" style="font-size:0.75rem;margin-bottom:3px">
                <span>${label}</span><strong>${val}/25</strong>
              </div>
              <div class="progress-track" style="height:6px">
                <div class="progress-fill" style="width:${pct}%"></div>
              </div>
            </div>
          `;
        };

        $("resumeDiagnostics").innerHTML = `
          <div class="fit-row-top" style="margin-bottom:6px;">
            <strong>ATS Readiness: <span class="badge ${badgeClass}">${ra.ats_score}/100</span></strong>
            <span class="muted">${ra.word_count} words • ${Object.keys(ra.detected_skills || {}).length} skills • ${(ra.quantified_metrics ||
            []).length} metrics</span>
          </div>
          <div class="ats-mini-grid">
            ${miniBar("Sections Structure", bd.sections)}
            ${miniBar("Skill Density", bd.skills_density)}
            ${miniBar("Impact & Action Verbs", bd.impact_and_verbs)}
            ${miniBar("Profile Completeness", bd.completeness)}
          </div>
          <ul class="bullet-list">
            ${(ra.recommendations || []).map((r) => `<li>${esc(r)}</li>`).join("")}
          </ul>
        `;
      }

      function renderSkillCalibration() {
        const merged = { ...(state.report.merged_skills || {}), ...state.manualSkillsDraft };
        const skills = Object.entries(merged)
          .filter(([, lvl]) => Number(lvl) > 0)
          .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));

        $("skillCalibrationGrid").innerHTML = skills.length
          ? skills
              .map(([skill, lvl]) => {
                const cat = state.taxonomy.skills[skill]?.category || "General";
                const numLvl = Number(lvl);
                const buttons = [1, 2, 3, 4, 5]
                  .map(
                    (n) =>
                      `<button type="button" class="rating-btn ${numLvl === n ? "active" : ""}" data-skill="${esc(skill)}" data-lvl="${n}"
                      title="${LEVEL_NAMES[n]}">${n}</button>`
                  )
                  .join("");
                return `
                  <div class="skill-calib-card">
                    <div class="skill-calib-top">
                      <div>
                        <strong style="font-size:0.88rem">${esc(skill)}</strong>
                        <div class="muted" style="font-size:0.74rem">${esc(cat)} • ${LEVEL_NAMES[numLvl] || "Working"}</div>
                      </div>
                      <button type="button" class="btn btn-ghost btn-sm remove-skill-btn" data-skill="${esc(skill)}" title="Remove
                      skill">✕</button>
                    </div>
                    <div class="rating-dots">${buttons}</div>
                  </div>
                `;
              })
              .join("")
          : `<p class="muted">No skills verified yet. Scan your resume above or add skills using the selector.</p>`;

        $("skillCalibrationGrid")
          .querySelectorAll(".rating-btn")
          .forEach((btn) => {
            btn.addEventListener("click", () => {
              state.manualSkillsDraft[btn.dataset.skill] = Number(btn.dataset.lvl);
              setDirty(true);
              renderSkillCalibration();
            });
          });

        $("skillCalibrationGrid")
          .querySelectorAll(".remove-skill-btn")
          .forEach((btn) => {
            btn.addEventListener("click", () => {
              state.manualSkillsDraft[btn.dataset.skill] = 0;
              setDirty(true);
              renderSkillCalibration();
            });
          });
      }

      function renderGapMatrix() {
        const ga = state.report.gap_analysis;
        $("gapSummarySub").textContent =
          `${ga.role_title} (${ga.company_tier}) — ${ga.coverage_pct}% skill coverage • ${ga.critical_satisfaction_pct}% critical skills ready •
          ${ga.total_hours_to_close}h estimated gap effort`;

        const query = (state.gapSearch || "").trim().toLowerCase();
        const items = ga.all_items.filter((item) => {
          const matchesFilter = state.gapFilter === "all" || item.status === state.gapFilter;
          const matchesSearch = !query || item.skill.toLowerCase().includes(query) || item.category.toLowerCase().includes(query);
          return matchesFilter && matchesSearch;
        });

        const statusMap = {
          strong: { label: "Ready", cls: "badge-emerald" },
          level_up: { label: "Level Up", cls: "badge-amber" },
          critical_gap: { label: "Critical Gap", cls: "badge-rose" },
          core_gap: { label: "Core Gap", cls: "badge-amber" },
          differentiator_gap: { label: "Bonus Edge", cls: "badge-indigo" },
        };

        $("gapMatrixList").innerHTML = items.length
          ? items
              .map((item) => {
                const st = statusMap[item.status] || statusMap.core_gap;
                const pct = Math.min(100, Math.round((item.current_level / Math.max(1, item.target_level)) * 100));
                return `
                  <div class="gap-card">
                    <div class="gap-card-head">
                      <div>
                        <strong>${esc(item.skill)}</strong>
                        <div class="muted" style="font-size:0.76rem">${esc(item.category)} • ${esc(item.importance)}</div>
                      </div>
                      <span class="badge ${st.cls}">${st.label}</span>
                    </div>
                    <div>
                      <div class="fit-row-top" style="font-size:0.78rem;margin-bottom:4px;">
                        <span>Current: ${esc(item.current_label)} (${item.current_level}/5)</span>
                        <span>Target: ${esc(item.target_label)} (${item.target_level}/5)</span>
                      </div>
                      <div class="progress-track">
                        <div class="progress-fill" style="width:${pct}%"></div>
                      </div>
                    </div>
                    <div class="muted" style="font-size:0.78rem">
                      ${item.gap_levels > 0 ? `Est. ~${item.estimated_hours}h to close • Priority ${item.priority_score}` : "Benchmark
                      achieved!"}
                    </div>
                    <div class="resource-links">
                      ${(item.resources || [])
                        .map((r) => `<a class="resource-pill" href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">${esc(r.title)}
                        ↗</a>`)
                        .join("")}
                    </div>
                  </div>
                `;
              })
              .join("")
          : `<p class="muted">No skills match your current filter or search.</p>`;
      }

      function renderRoadmap() {
        const road = state.report.roadmap;
        const allMilestones = road.milestones || [];
        const doneCount = allMilestones.filter((m) => state.progress[m.id]?.completed).length;
        const pct = allMilestones.length ? Math.round((doneCount / allMilestones.length) * 100) : 0;

        $("roadmapProgressBadge").textContent = `${doneCount}/${allMilestones.length} Weeks (${pct}%)`;
        $("roadmapSummaryBanner").innerHTML = `
          <div>
            <h2 style="margin:0 0 4px">${road.timeline_weeks}-Week Placement Execution Plan</h2>
            <div class="muted" style="font-size:0.86rem">
              ${road.weekly_hours} hrs/week (${road.total_planned_hours}h planned vs. ${road.estimated_gap_hours}h estimated gap effort)
            </div>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap">
            ${road.phases.map((ph) => `<span class="badge badge-indigo">P${ph.phase}: ${esc(ph.weeks)}</span>`).join("")}
            <span class="badge badge-emerald">${esc(road.pacing_status)}</span>
          </div>
        `;

        const visibleMilestones = allMilestones.filter(
          (m) => state.roadmapPhase === "all" || String(m.phase) === state.roadmapPhase
        );

        $("roadmapTimeline").innerHTML = visibleMilestones
          .map((m) => {
            const saved = state.progress[m.id] || {};
            const done = Boolean(saved.completed);
            return `
              <div class="milestone-card ${done ? "completed" : ""}">
                <input type="checkbox" class="milestone-check" data-milestone="${esc(m.id)}" ${done ? "checked" : ""} aria-label="Mark Week
                ${m.week} complete"/>
                <div class="milestone-body">
                  <div class="milestone-meta">
                    <span class="badge badge-indigo">Week ${m.week}</span>
                    <span class="badge badge-amber">Phase ${m.phase}: ${esc(m.phase_name)}</span>
                    <span class="muted" style="font-size:0.78rem">~${m.estimated_hours} hrs</span>
                  </div>
                  <strong style="font-size:0.96rem">${esc(m.title)}</strong>
                  <ul class="milestone-tasks">
                    ${m.tasks.map((t) => `<li>${esc(t)}</li>`).join("")}
                  </ul>
                  <div class="muted" style="font-size:0.8rem"><strong>Deliverable:</strong> ${esc(m.deliverable)}</div>
                  <div class="resource-links" style="margin-top:8px;">
                    ${(m.resources || [])
                      .map((r) => `<a class="resource-pill" href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">${esc(r.title)}
                      ↗</a>`)
                      .join("")}
                  </div>
                  <div class="milestone-note-row">
                    <input type="text" class="milestone-note-input" data-note-for="${esc(m.id)}" value="${esc(saved.notes || "")}"
                    placeholder="Add personal study note or link..." />
                    <button type="button" class="btn btn-secondary btn-sm save-note-btn" data-milestone="${esc(m.id)}">Save Note</button>
                  </div>
                </div>
              </div>
            `;
          })
          .join("");

        $("roadmapTimeline")
          .querySelectorAll(".milestone-check")
          .forEach((chk) => {
            chk.addEventListener("change", async () => {
              const noteInput = $("roadmapTimeline").querySelector(`[data-note-for="${chk.dataset.milestone}"]`);
              try {
                const res = await api("/api/roadmap/milestone", {
                  method: "POST",
                  body: JSON.stringify({
                    milestone_id: chk.dataset.milestone,
                    completed: chk.checked,
                    notes: noteInput ? noteInput.value : "",
                  }),
                });
                state.progress = res.progress;
                renderNavBadges();
                renderOverview();
                renderRoadmap();
                showToast(chk.checked ? "Milestone marked complete!" : "Milestone reopened.");
              } catch (err) {
                showToast(err.message, true);
              }
            });
          });

        $("roadmapTimeline")
          .querySelectorAll(".save-note-btn")
          .forEach((btn) => {
            btn.addEventListener("click", async () => {
              const mid = btn.dataset.milestone;
              const noteInput = $("roadmapTimeline").querySelector(`[data-note-for="${mid}"]`);
              const completed = Boolean(state.progress[mid]?.completed);
              try {
                const res = await api("/api/roadmap/milestone", {
                  method: "POST",
                  body: JSON.stringify({ milestone_id: mid, completed, notes: noteInput?.value || "" }),
                });
                state.progress = res.progress;
                showToast("Milestone note saved.");
              } catch (err) {
                showToast(err.message, true);
              }
            });
          });

        $("capstoneGrid").innerHTML = (road.capstones || [])
          .map(
            (c, idx) => `
            <div class="capstone-card">
              <strong>${esc(c.title)}</strong>
              <p class="muted" style="margin:0;font-size:0.82rem">${esc(c.why_it_fits)}</p>
              <div class="chip-grid">
                ${c.target_skills.map((s) => `<span class="badge badge-indigo">${esc(s)}</span>`).join("")}
              </div>
              <ul class="bullet-list">
                ${c.milestones.map((step) => `<li>${esc(step)}</li>`).join("")}
              </ul>
              <div class="bullet-preview">
                <div class="fit-row-top" style="margin-bottom:4px">
                  <strong>Resume Bullet Template</strong>
                  <button type="button" class="btn btn-ghost btn-sm copy-bullet-btn" data-bullet-idx="${idx}">Copy</button>
                </div>
                ${esc(c.resume_bullet_template)}
              </div>
            </div>`
          )
          .join("");

        $("capstoneGrid")
          .querySelectorAll(".copy-bullet-btn")
          .forEach((btn) => {
            btn.addEventListener("click", async () => {
              const text = road.capstones[Number(btn.dataset.bulletIdx)]?.resume_bullet_template || "";
              try {
                await navigator.clipboard.writeText(text);
                showToast("Resume bullet copied to clipboard!");
              } catch (_) {
                showToast("Select and copy the bullet text manually.", true);
              }
            });
          });
      }

      function renderInterviewStudio() {
        const ip = state.report.interview_plan;
        $("interviewStrategySub").textContent = `${ip.company_tier} — ${ip.tier_strategy}`;
        $("dsaTotalSub").textContent = `Target: ~${ip.total_target_problems} curated problems across high-yield patterns`;

        $("loopBreakdownList").innerHTML = ip.loop_breakdown
          .map(
            (r) => `
            <div class="loop-item">
              <div class="fit-row-top">
                <strong>${esc(r.round)}</strong>
                <span class="badge badge-indigo">${r.weight_pct}% • ${r.weekly_hours}h/wk</span>
              </div>
              <div class="muted" style="font-size:0.8rem;margin-top:4px">${esc(r.focus)}</div>
            </div>`
          )
          .join("");

        $("dsaPlanList").innerHTML = ip.dsa_plan
          .map(
            (d) => `
            <div class="loop-item">
              <div class="fit-row-top">
                <span>${esc(d.topic)}</span>
                <span class="badge ${d.priority === "High" ? "badge-rose" : "badge-amber"}">${d.target_problems} problems</span>
              </div>
            </div>`
          )
          .join("");

        $("designTopicsList").innerHTML = ip.system_design_topics.map((t) => `<li>${esc(t)}</li>`).join("");

        const allQuestions = [
          ...ip.practice_questions.map((q) => ({ ...q, kind: "technical" })),
          ...ip.star_prompts.map((s) => ({
            id: s.id,
            round: `STAR: ${s.theme}`,
            difficulty: "Behavioral",
            question: s.prompt,
            hints: [s.star_tips],
            rubric: ["Situation & Task clarity", "Individual technical Action", "Quantified Result"],
            kind: "behavioral",
          })),
        ];

        const practicedEntries = allQuestions
          .map((q) => state.interviewPractice[q.id])
          .filter((entry) => entry && entry.confidence_score > 0);
        const avgConf = practicedEntries.length
          ? (practicedEntries.reduce((acc, e) => acc + e.confidence_score, 0) / practicedEntries.length).toFixed(1)
          : "—";
        $("interviewLabStats").textContent = `${practicedEntries.length}/${allQuestions.length} practiced • Avg confidence: ${avgConf}/5`;

        if (!state.selectedQuestionId || !allQuestions.some((q) => q.id === state.selectedQuestionId)) {
          state.selectedQuestionId = allQuestions[0]?.id || null;
        }

        $("questionSelectorList").innerHTML = allQuestions
          .map((q) => {
            const saved = state.interviewPractice[q.id];
            return `
              <button type="button" class="question-item ${q.id === state.selectedQuestionId ? "active" : ""}" data-qid="${esc(q.id)}">
                <div class="fit-row-top">
                  <span class="badge badge-indigo">${esc(q.round)}</span>
                  ${saved?.confidence_score ? `<span class="badge badge-emerald">${saved.confidence_score}/5</span>` : ""}
                </div>
                <div style="font-size:0.84rem;margin-top:6px;font-weight:550">${esc(q.question.slice(0, 92))}${q.question.length > 92 ? "..." :
                ""}</div>
              </button>
            `;
          })
          .join("");

        $("questionSelectorList")
          .querySelectorAll(".question-item")
          .forEach((btn) => {
            btn.addEventListener("click", () => {
              state.selectedQuestionId = btn.dataset.qid;
              renderInterviewStudio();
            });
          });

        const activeQ = allQuestions.find((q) => q.id === state.selectedQuestionId);
        if (!activeQ) return;

        const saved = state.interviewPractice[activeQ.id] || { answer_text: "", confidence_score: 3, ai_feedback: "" };
        $("questionWorkspace").innerHTML = `
          <div class="fit-row-top">
            <span class="badge badge-indigo">${esc(activeQ.round)}</span>
            <span class="badge badge-amber">${esc(activeQ.difficulty)}</span>
          </div>
          <h3 style="margin:0;font-size:1.02rem">${esc(activeQ.question)}</h3>
          <details>
            <summary class="muted" style="cursor:pointer;font-size:0.82rem;font-weight:600">Reveal Hints &amp; Interviewer Rubric</summary>
            <div style="margin-top:8px;font-size:0.82rem">
              <strong>Hints:</strong>
              <ul class="bullet-list">${activeQ.hints.map((h) => `<li>${esc(h)}</li>`).join("")}</ul>
              <strong>Rubric Pillars:</strong>
              <ul class="bullet-list">${activeQ.rubric.map((r) => `<li>${esc(r)}</li>`).join("")}</ul>
            </div>
          </details>
          <label class="field">
            <span>Your Structured Answer / Approach</span>
            <textarea id="mockAnswerInput" rows="7" placeholder="Outline your algorithm, complexity, architecture trade-offs, or STAR
            story...">${esc(saved.answer_text)}</textarea>
          </label>
          <div class="fit-row-top" style="flex-wrap:wrap;gap:10px">
            <div style="display:flex;align-items:center;gap:8px">
              <span class="muted" style="font-size:0.82rem">Self-Confidence:</span>
              <select id="mockConfidenceSelect" style="width:auto">
                ${[1, 2, 3, 4, 5]
                  .map((n) => `<option value="${n}" ${Number(saved.confidence_score || 3) === n ? "selected" : ""}>${n} / 5</option>`)
                  .join("")}
              </select>
            </div>
            <div style="display:flex;gap:8px">
              <button type="button" class="btn btn-secondary btn-sm" id="savePracticeBtn">Save Draft</button>
              <button type="button" class="btn btn-primary btn-sm" id="evalPracticeBtn">Evaluate Answer</button>
            </div>
          </div>
          <div id="mockFeedbackBox" class="coach-box ${saved.ai_feedback ? "" : "hidden"}">${esc(saved.ai_feedback)}</div>
        `;

        $("savePracticeBtn").addEventListener("click", async () => {
          await savePractice(activeQ.id, saved.ai_feedback || "");
        });

        $("evalPracticeBtn").addEventListener("click", async () => {
          const answer = $("mockAnswerInput").value;
          $("evalPracticeBtn").disabled = true;
          $("evalPracticeBtn").textContent = "Evaluating...";
          try {
            const evalRes = await api("/api/coach", {
              method: "POST",
              body: JSON.stringify({
                mode: "interview_eval",
                question: activeQ.question,
                rubric: activeQ.rubric,
                answer,
              }),
            });
            const feedback = evalRes.warning ? `${evalRes.warning}\n\n${evalRes.feedback}` : evalRes.feedback;
            await savePractice(activeQ.id, feedback);
          } catch (err) {
            showToast(err.message, true);
          } finally {
            if ($("evalPracticeBtn")) {
              $("evalPracticeBtn").disabled = false;
              $("evalPracticeBtn").textContent = "Evaluate Answer";
            }
          }
        });
      }

      async function savePractice(questionId, aiFeedback) {
        const answerText = $("mockAnswerInput").value;
        const confidenceScore = Number($("mockConfidenceSelect").value || 3);
        try {
          const res = await api("/api/interview/practice", {
            method: "POST",
            body: JSON.stringify({
              question_id: questionId,
              answer_text: answerText,
              confidence_score: confidenceScore,
              ai_feedback: aiFeedback,
            }),
          });
          state.interviewPractice = res.interview_practice;
          renderNavBadges();
          renderInterviewStudio();
          showToast("Interview practice saved.");
        } catch (err) {
          showToast(err.message, true);
        }
      }

      function renderLlmStatus() {
        const s = state.llmSettings || { provider: "local" };
        if (s.provider === "local" || !s.has_api_key) {
          $("llmStatusLabel").textContent = "Engine: Local AI";
        } else {
          $("llmStatusLabel").textContent = `Engine: ${s.provider.toUpperCase()} Live`;
        }
      }

      function renderAll() {
        renderNavBadges();
        renderOverview();
        renderProfileLab();
        renderGapMatrix();
        renderRoadmap();
        renderInterviewStudio();
        renderLlmStatus();
      }

      function populateSelects() {
        const { roles, company_tiers, skills, personas } = state.taxonomy;
        $("inputTargetRole").innerHTML = roles.map((r) => `<option value="${esc(r.id)}">${esc(r.title)}</option>`).join("");
        $("inputCompanyTier").innerHTML = company_tiers.map((t) => `<option value="${esc(t.id)}">${esc(t.label)}</option>`).join("");
        $("addSkillSelect").innerHTML = Object.keys(skills)
          .sort()
          .map((s) => `<option value="${esc(s)}">${esc(s)} (${esc(skills[s].category)})</option>`)
          .join("");
        $("personaSelect").innerHTML =
          `<option value="">Try Sample Student...</option>` +
          personas.map((p) => `<option value="${esc(p.id)}">${esc(p.label)}</option>`).join("");
      }

      function syncDetectedSkills(resumeAnalysis) {
        const detected = resumeAnalysis?.detected_skills || {};
        Object.entries(detected).forEach(([skill, info]) => {
          if (state.manualSkillsDraft[skill] === undefined) {
            state.manualSkillsDraft[skill] = info.inferred_level || 2;
          }
        });
        renderSkillCalibration();
      }

      async function handleResumeFile(file) {
        if (!file) return;
        const reader = new FileReader();
        reader.onload = async () => {
          try {
            const base64 = String(reader.result).split(",")[1] || "";
            const res = await api("/api/parse-resume", {
              method: "POST",
              body: JSON.stringify({ filename: file.name, content_base64: base64 }),
            });
            $("inputResumeText").value = res.extracted_text;
            renderResumeDiagnostics(res.resume_analysis);
            syncDetectedSkills(res.resume_analysis);
            setDirty(true);
            showToast(
              `Parsed ${file.name} (${Object.keys(res.resume_analysis.detected_skills).length} skills detected). Click Save to regenerate plan.`
            );
          } catch (err) {
            showToast(err.message, true);
          }
        };
        reader.readAsDataURL(file);
      }

      async function submitProfileUpdate(overridePayload = null) {
        const payload = overridePayload || {
          name: $("inputName").value,
          degree: $("inputDegree").value,
          target_role: $("inputTargetRole").value,
          company_tier: $("inputCompanyTier").value,
          timeline_weeks: Number($("inputTimeline").value),
          weekly_hours: Number($("inputHours").value),
          career_goal: $("inputGoal").value,
          resume_text: $("inputResumeText").value,
          interests: state.interestsDraft,
          manual_skills: state.manualSkillsDraft,
        };
        try {
          const res = await api("/api/profile", { method: "POST", body: JSON.stringify(payload) });
          state.profile = res.profile;
          state.report = res.report;
          state.manualSkillsDraft = { ...(res.profile.manual_skills || {}) };
          state.interestsDraft = [...(res.profile.interests || [])];
          renderAll();
          showToast("Intelligence plan updated!");
        } catch (err) {
          showToast(err.message, true);
        }
      }

      function bindEvents() {
        document.querySelectorAll(".nav-item").forEach((btn) => {
          btn.addEventListener("click", () => switchView(btn.dataset.view));
        });

        document.querySelectorAll("[data-jump]").forEach((btn) => {
          btn.addEventListener("click", () => switchView(btn.dataset.jump));
        });

        $("themeToggleBtn").addEventListener("click", () => {
          const curr = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
          applyTheme(curr === "dark" ? "light" : "dark");
        });

        ["inputName", "inputDegree", "inputTargetRole", "inputCompanyTier", "inputGoal", "inputResumeText"].forEach((id) => {
          $(id).addEventListener("input", () => setDirty(true));
          $(id).addEventListener("change", () => setDirty(true));
        });

        $("inputTimeline").addEventListener("input", (e) => {
          $("timelineVal").textContent = e.target.value;
          setDirty(true);
        });
        $("inputHours").addEventListener("input", (e) => {
          $("hoursVal").textContent = e.target.value;
          setDirty(true);
        });

        $("profileForm").addEventListener("submit", async (e) => {
          e.preventDefault();
          await submitProfileUpdate();
        });

        $("bannerSaveBtn").addEventListener("click", async () => {
          await submitProfileUpdate();
        });

        $("quickAnalyzeBtn").addEventListener("click", async () => {
          await submitProfileUpdate();
        });

        $("startFreshBtn").addEventListener("click", () => {
          $("inputName").value = "";
          $("inputDegree").value = "";
          $("inputGoal").value = "";
          $("inputResumeText").value = "";
          state.interestsDraft = [];
          state.manualSkillsDraft = {};
          renderInterestChips();
          renderSkillCalibration();
          setDirty(true);
          $("inputName").focus();
          showToast("Cleared form — enter your details & resume, then click Save.");
        });

        $("personaSelect").addEventListener("change", async (e) => {
          const pid = e.target.value;
          if (!pid) return;
          try {
            const res = await api("/api/persona", { method: "POST", body: JSON.stringify({ persona_id: pid }) });
            state.profile = res.profile;
            state.report = res.report;
            state.progress = res.progress || {};
            state.interviewPractice = res.interview_practice || {};
            state.manualSkillsDraft = { ...(res.profile.manual_skills || {}) };
            state.interestsDraft = [...(res.profile.interests || [])];
            renderAll();
            showToast(`Loaded sample student: ${res.profile.name}`);
          } catch (err) {
            showToast(err.message, true);
          } finally {
            e.target.value = "";
          }
        });

        $("resumeFileInput").addEventListener("change", (e) => {
          handleResumeFile(e.target.files?.[0]);
        });

        const dz = $("resumeDropzone");
        dz.addEventListener("dragover", (e) => {
          e.preventDefault();
          dz.classList.add("drag-over");
        });
        dz.addEventListener("dragleave", () => dz.classList.remove("drag-over"));
        dz.addEventListener("drop", (e) => {
          e.preventDefault();
          dz.classList.remove("drag-over");
          handleResumeFile(e.dataTransfer?.files?.[0]);
        });

        $("scanResumeBtn").addEventListener("click", async () => {
          try {
            const res = await api("/api/parse-resume", {
              method: "POST",
              body: JSON.stringify({ resume_text: $("inputResumeText").value }),
            });
            renderResumeDiagnostics(res.resume_analysis);
            syncDetectedSkills(res.resume_analysis);
            setDirty(true);
            showToast("Resume scanned & skills extracted!");
          } catch (err) {
            showToast(err.message, true);
          }
        });

        $("addSkillBtn").addEventListener("click", () => {
          const skill = $("addSkillSelect").value;
          if (!skill) return;
          if (!state.manualSkillsDraft[skill]) {
            state.manualSkillsDraft[skill] = 2;
          }
          setDirty(true);
          renderSkillCalibration();
        });

        $("gapSearchInput").addEventListener("input", (e) => {
          state.gapSearch = e.target.value;
          renderGapMatrix();
        });

        $("gapFilterPills").querySelectorAll(".pill").forEach((pill) => {
          pill.addEventListener("click", () => {
            state.gapFilter = pill.dataset.filter;
            $("gapFilterPills").querySelectorAll(".pill").forEach((p) => p.classList.remove("active"));
            pill.classList.add("active");
            renderGapMatrix();
          });
        });

        $("roadmapPhasePills").querySelectorAll(".pill").forEach((pill) => {
          pill.addEventListener("click", () => {
            state.roadmapPhase = pill.dataset.phase;
            $("roadmapPhasePills").querySelectorAll(".pill").forEach((p) => p.classList.remove("active"));
            pill.classList.add("active");
            renderRoadmap();
          });
        });

        $("printPlanBtn").addEventListener("click", () => window.print());

        $("runStrategyCoachBtn").addEventListener("click", async () => {
          $("strategyMemoBox").textContent = "Generating placement strategy memo...";
          try {
            const res = await api("/api/coach", { method: "POST", body: JSON.stringify({ mode: "strategy" }) });
            $("strategyMemoBox").textContent = res.warning ? `${res.warning}\n\n${res.feedback}` : res.feedback;
          } catch (err) {
            $("strategyMemoBox").textContent = err.message;
          }
        });

        $("runResumeCritiqueBtn").addEventListener("click", async () => {
          const box = $("resumeCritiqueBox");
          box.classList.remove("hidden");
          box.textContent = "Analyzing resume bullets...";
          try {
            const res = await api("/api/coach", { method: "POST", body: JSON.stringify({ mode: "resume_critique" }) });
            box.textContent = res.warning ? `${res.warning}\n\n${res.feedback}` : res.feedback;
          } catch (err) {
            box.textContent = err.message;
          }
        });

        const updateTimerText = () => {
          const mins = String(Math.floor(state.timerSeconds / 60)).padStart(2, "0");
          const secs = String(state.timerSeconds % 60).padStart(2, "0");
          $("timerDisplay").textContent = `${mins}:${secs}`;
        };

        $("timerToggleBtn").addEventListener("click", () => {
          if (state.timerHandle) {
            clearInterval(state.timerHandle);
            state.timerHandle = null;
            $("timerToggleBtn").textContent = "Start Timer";
          } else {
            state.timerHandle = setInterval(() => {
              state.timerSeconds += 1;
              updateTimerText();
            }, 1000);
            $("timerToggleBtn").textContent = "Pause Timer";
          }
        });

        $("timerResetBtn").addEventListener("click", () => {
          clearInterval(state.timerHandle);
          state.timerHandle = null;
          state.timerSeconds = 0;
          $("timerToggleBtn").textContent = "Start Timer";
          updateTimerText();
        });

        $("openSettingsBtn").addEventListener("click", () => {
          $("llmProviderSelect").value = state.llmSettings?.provider || "local";
          $("llmModelInput").value = state.llmSettings?.model || "";
          $("llmApiKeyInput").value = "";
          $("settingsModal").classList.remove("hidden");
        });
        $("closeSettingsBtn").addEventListener("click", () => {
          $("settingsModal").classList.add("hidden");
        });
        document.addEventListener("keydown", (e) => {
          if (e.key === "Escape") $("settingsModal").classList.add("hidden");
        });
        $("llmSettingsForm").addEventListener("submit", async (e) => {
          e.preventDefault();
          const body = {
            provider: $("llmProviderSelect").value,
            model: $("llmModelInput").value,
          };
          const key = $("llmApiKeyInput").value.trim();
          if (key) body.api_key = key;
          try {
            const res = await api("/api/settings/llm", { method: "POST", body: JSON.stringify(body) });
            state.llmSettings = res.llm_settings;
            renderLlmStatus();
            $("settingsModal").classList.add("hidden");
            showToast("AI provider settings saved.");
          } catch (err) {
            showToast(err.message, true);
          }
        });
      }

      async function init() {
        initTheme();
        try {
          const data = await api("/api/bootstrap");
          state.taxonomy = data.taxonomy;
          state.profile = data.profile;
          state.report = data.report;
          state.progress = data.progress || {};
          state.interviewPractice = data.interview_practice || {};
          state.llmSettings = data.llm_settings;
          state.manualSkillsDraft = { ...(data.profile.manual_skills || {}) };
          state.interestsDraft = [...(data.profile.interests || [])];
          populateSelects();
          bindEvents();
          renderAll();
        } catch (err) {
          showToast(`Initialization failed: ${err.message}`, true);
        }
      }

      init();
    })();

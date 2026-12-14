    :root {
      --bg: #f4f6fb;
      --bg-accent: radial-gradient(circle at 85% 0%, rgba(99, 102, 241, 0.08), transparent 45%),
                   radial-gradient(circle at 10% 10%, rgba(14, 165, 233, 0.06), transparent 40%);
      --surface: #ffffff;
      --surface-2: #f8fafc;
      --surface-3: #eef2f7;
      --sidebar-bg: #ffffff;
      --topbar-bg: rgba(255, 255, 255, 0.85);
      --border: #e2e8f0;
      --border-strong: #cbd5e1;
      --text: #0f172a;
      --text-soft: #334155;
      --muted: #64748b;
      --indigo: #4f46e5;
      --indigo-soft: rgba(79, 70, 229, 0.1);
      --cyan: #0891b2;
      --emerald: #059669;
      --emerald-soft: rgba(5, 150, 105, 0.12);
      --amber: #d97706;
      --amber-soft: rgba(217, 119, 6, 0.12);
      --rose: #e11d48;
      --rose-soft: rgba(225, 29, 72, 0.11);
      --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04);
      --shadow-md: 0 6px 20px -8px rgba(15, 23, 42, 0.09);
      --radius: 14px;
      --radius-sm: 10px;
      --font: "Inter", "Segoe UI", system-ui, -apple-system, sans-serif;
    }

    [data-theme="dark"] {
      --bg: #0b1120;
      --bg-accent: radial-gradient(circle at 85% 0%, rgba(99, 102, 241, 0.14), transparent 45%);
      --surface: #111827;
      --surface-2: #172033;
      --surface-3: #1e293b;
      --sidebar-bg: #0f172a;
      --topbar-bg: rgba(15, 23, 42, 0.84);
      --border: rgba(148, 163, 184, 0.16);
      --border-strong: rgba(148, 163, 184, 0.28);
      --text: #f1f5f9;
      --text-soft: #cbd5e1;
      --muted: #94a3b8;
      --indigo: #6366f1;
      --indigo-soft: rgba(99, 102, 241, 0.18);
      --cyan: #22d3ee;
      --emerald: #10b981;
      --emerald-soft: rgba(16, 185, 129, 0.18);
      --amber: #f59e0b;
      --amber-soft: rgba(245, 158, 11, 0.18);
      --rose: #f43f5e;
      --rose-soft: rgba(244, 63, 94, 0.18);
      --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.25);
      --shadow-md: 0 10px 26px -10px rgba(0, 0, 0, 0.45);
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      font-family: var(--font);
      background: var(--bg);
      background-image: var(--bg-accent);
      color: var(--text);
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
      font-variant-numeric: tabular-nums;
    }

    .sr-only {
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip: rect(0 0 0 0);
    }

    .app-shell {
      display: flex;
      min-height: 100vh;
    }

    /* Sidebar */
    .sidebar {
      width: 264px;
      flex-shrink: 0;
      background: var(--sidebar-bg);
      border-right: 1px solid var(--border);
      padding: 22px 16px;
      display: flex;
      flex-direction: column;
      gap: 22px;
      position: sticky;
      top: 0;
      height: 100vh;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 4px 6px;
    }

    .brand-mark {
      width: 40px;
      height: 40px;
      border-radius: 12px;
      background: linear-gradient(135deg, #4f46e5, #06b6d4);
      display: grid;
      place-items: center;
      font-weight: 800;
      font-size: 0.95rem;
      color: #ffffff;
      box-shadow: 0 6px 14px -4px rgba(79, 70, 229, 0.45);
    }

    .brand-title {
      font-weight: 750;
      font-size: 1.02rem;
      letter-spacing: -0.02em;
    }

    .brand-sub {
      font-size: 0.74rem;
      color: var(--muted);
    }

    .nav-section-label {
      font-size: 0.7rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--muted);
      padding: 0 10px;
      margin-bottom: 4px;
    }

    .nav-list {
      display: flex;
      flex-direction: column;
      gap: 4px;
      flex: 1;
    }

    .nav-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 10px 12px;
      border-radius: 10px;
      border: 1px solid transparent;
      background: transparent;
      color: var(--text-soft);
      font-size: 0.89rem;
      font-weight: 500;
      cursor: pointer;
      text-align: left;
      transition: all 0.16s ease;
    }

    .nav-item-left {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .nav-item:hover {
      background: var(--surface-2);
      color: var(--text);
    }

    .nav-item.active {
      background: var(--indigo-soft);
      border-color: rgba(79, 70, 229, 0.22);
      color: var(--indigo);
      font-weight: 650;
    }

    [data-theme="dark"] .nav-item.active {
      color: #c7d2fe;
    }

    .nav-icon {
      font-size: 0.95rem;
      width: 20px;
      text-align: center;
      opacity: 0.9;
    }

    .nav-pill {
      font-size: 0.71rem;
      font-weight: 700;
      padding: 2px 7px;
      border-radius: 999px;
      background: var(--surface-3);
      color: var(--muted);
    }

    .sidebar-tip {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 11px 12px;
      font-size: 0.77rem;
      color: var(--text-soft);
    }

    .sidebar-tip p {
      margin: 4px 0 0;
      color: var(--muted);
      line-height: 1.45;
    }

    .sidebar-footer {
      border-top: 1px solid var(--border);
      padding-top: 14px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .llm-status-pill {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 0.78rem;
      font-weight: 500;
      color: var(--text-soft);
      padding: 8px 10px;
      border-radius: 9px;
      background: var(--surface-2);
      border: 1px solid var(--border);
    }

    .status-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--emerald);
      box-shadow: 0 0 0 3px var(--emerald-soft);
    }

    /* Main Workspace */
    .main-area {
      flex: 1;
      min-width: 0;
      display: flex;
      flex-direction: column;
    }

    .topbar {
      position: sticky;
      top: 0;
      z-index: 20;
      padding: 14px 28px;
      border-bottom: 1px solid var(--border);
      background: var(--topbar-bg);
      backdrop-filter: blur(12px);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .topbar h1 {
      margin: 0;
      font-size: 1.22rem;
      font-weight: 750;
      letter-spacing: -0.02em;
    }

    .topbar p {
      margin: 2px 0 0;
      font-size: 0.83rem;
    }

    .topbar-actions {
      display: flex;
      align-items: center;
      gap: 9px;
      flex-wrap: wrap;
    }

    .persona-picker select {
      width: 225px;
      font-size: 0.83rem;
      padding: 8px 10px;
    }

    .content-scroll {
      padding: 24px 28px 48px;
      max-width: 1380px;
      width: 100%;
      margin: 0 auto;
      flex: 1;
    }

    .view {
      display: none;
      flex-direction: column;
      gap: 20px;
      animation: fadeIn 0.2s ease;
    }

    .view.active {
      display: flex;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(4px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Hero Banner & Guided Flow */
    .hero-banner {
      background: linear-gradient(125deg, #4f46e5 0%, #2563eb 52%, #0891b2 100%);
      color: #ffffff;
      border-radius: var(--radius);
      padding: 20px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 20px;
      flex-wrap: wrap;
      box-shadow: 0 12px 28px -12px rgba(79, 70, 229, 0.55);
    }

    .hero-banner h2 {
      margin: 0 0 4px;
      font-size: 1.2rem;
      font-weight: 750;
      letter-spacing: -0.015em;
    }

    .hero-meta {
      font-size: 0.86rem;
      color: rgba(255, 255, 255, 0.88);
      max-width: 720px;
    }

    .hero-actions {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .btn-hero {
      background: rgba(255, 255, 255, 0.16);
      color: #ffffff;
      border: 1px solid rgba(255, 255, 255, 0.28);
      backdrop-filter: blur(6px);
    }

    .btn-hero:hover {
      background: rgba(255, 255, 255, 0.26);
    }

    .btn-hero-solid {
      background: #ffffff;
      color: #312e81;
    }

    .btn-hero-solid:hover {
      background: #f8fafc;
    }

    .step-strip {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
    }

    .step-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      padding: 12px 14px;
      display: flex;
      align-items: center;
      gap: 12px;
      cursor: pointer;
      text-align: left;
      transition: all 0.16s ease;
      box-shadow: var(--shadow-sm);
    }

    .step-card:hover {
      border-color: var(--indigo);
      transform: translateY(-1px);
      box-shadow: var(--shadow-md);
    }

    .step-num {
      width: 28px;
      height: 28px;
      border-radius: 8px;
      background: var(--indigo-soft);
      color: var(--indigo);
      font-weight: 750;
      font-size: 0.82rem;
      display: grid;
      place-items: center;
      flex-shrink: 0;
    }

    [data-theme="dark"] .step-num {
      color: #c7d2fe;
    }

    .step-title {
      font-size: 0.84rem;
      font-weight: 650;
      color: var(--text);
    }

    .step-desc {
      font-size: 0.75rem;
      color: var(--muted);
    }

    /* Cards & Grids */
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 20px 22px;
      box-shadow: var(--shadow-sm);
    }

    .card-header {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 14px;
      margin-bottom: 16px;
      flex-wrap: wrap;
    }

    .card-header h2 {
      margin: 0;
      font-size: 1.03rem;
      font-weight: 700;
      letter-spacing: -0.01em;
    }

    .card-header p {
      margin: 2px 0 0;
      font-size: 0.82rem;
    }

    .muted {
      color: var(--muted);
    }

    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(4, minmax(190px, 1fr));
      gap: 16px;
    }

    .kpi-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 18px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      box-shadow: var(--shadow-sm);
      transition: transform 0.16s ease, box-shadow 0.16s ease;
    }

    .kpi-card:hover {
      transform: translateY(-2px);
      box-shadow: var(--shadow-md);
    }

    .kpi-label {
      font-size: 0.74rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--muted);
    }

    .kpi-value {
      font-size: 1.85rem;
      font-weight: 800;
      letter-spacing: -0.03em;
      margin: 4px 0 2px;
    }

    .kpi-sub {
      font-size: 0.78rem;
      color: var(--muted);
    }

    .two-col-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 20px;
    }

    /* Buttons & Inputs */
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 9px 15px;
      border-radius: 9px;
      border: 1px solid transparent;
      font-size: 0.85rem;
      font-weight: 600;
      cursor: pointer;
      text-decoration: none;
      transition: all 0.15s ease;
      white-space: nowrap;
    }

    .btn-sm {
      padding: 6px 11px;
      font-size: 0.79rem;
    }

    .full-width {
      width: 100%;
    }

    .btn-primary {
      background: linear-gradient(135deg, #4f46e5, #4338ca);
      color: #ffffff;
      box-shadow: 0 4px 12px -4px rgba(79, 70, 229, 0.5);
    }

    .btn-primary:hover {
      filter: brightness(1.07);
      transform: translateY(-1px);
    }

    .btn-secondary {
      background: var(--surface-2);
      border-color: var(--border-strong);
      color: var(--text);
    }

    .btn-secondary:hover {
      background: var(--surface-3);
    }

    .btn-ghost {
      background: transparent;
      color: var(--text-soft);
      border-color: var(--border);
    }

    .btn-ghost:hover {
      color: var(--text);
      background: var(--surface-2);
    }

    select,
    input[type="text"],
    input[type="password"],
    textarea {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 9px;
      color: var(--text);
      padding: 9px 12px;
      font-family: inherit;
      font-size: 0.87rem;
      width: 100%;
      transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    select:focus,
    input:focus,
    textarea:focus {
      outline: none;
      border-color: var(--indigo);
      box-shadow: 0 0 0 3px var(--indigo-soft);
    }

    input[type="range"] {
      accent-color: var(--indigo);
      width: 100%;
      cursor: pointer;
    }

    .badge {
      display: inline-flex;
      align-items: center;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 0.73rem;
      font-weight: 650;
    }

    .badge-indigo {
      background: var(--indigo-soft);
      color: var(--indigo);
    }
    [data-theme="dark"] .badge-indigo { color: #a5b4fc; }

    .badge-emerald {
      background: var(--emerald-soft);
      color: var(--emerald);
    }
    [data-theme="dark"] .badge-emerald { color: #6ee7b7; }

    .badge-amber {
      background: var(--amber-soft);
      color: var(--amber);
    }
    [data-theme="dark"] .badge-amber { color: #fcd34d; }

    .badge-rose {
      background: var(--rose-soft);
      color: var(--rose);
    }
    [data-theme="dark"] .badge-rose { color: #fda4af; }

    /* Radar & Fit */
    .radar-wrap {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 8px;
    }

    .radar-legend {
      display: flex;
      gap: 20px;
      font-size: 0.8rem;
      color: var(--muted);
    }

    .legend-dot {
      display: inline-block;
      width: 10px;
      height: 10px;
      border-radius: 3px;
      margin-right: 6px;
    }

    .fit-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .fit-row {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .fit-row-clickable {
      padding: 7px 9px;
      border-radius: 9px;
      border: 1px solid transparent;
      cursor: pointer;
      transition: background 0.14s ease, border-color 0.14s ease;
    }

    .fit-row-clickable:hover {
      background: var(--surface-2);
      border-color: var(--border);
    }

    .unsaved-banner {
      background: var(--amber-soft);
      border: 1px solid rgba(217, 119, 6, 0.35);
      color: var(--text);
      border-radius: var(--radius-sm);
      padding: 11px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      font-size: 0.85rem;
    }

    .flow-footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding-top: 4px;
      flex-wrap: wrap;
    }

    .gap-controls {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .gap-search-input {
      width: 190px !important;
      padding: 6px 11px !important;
      font-size: 0.82rem !important;
    }

    .fit-row-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      font-size: 0.85rem;
    }

    .progress-track {
      height: 8px;
      background: var(--surface-3);
      border-radius: 999px;
      overflow: hidden;
    }

    .progress-fill {
      height: 100%;
      border-radius: 999px;
      background: linear-gradient(90deg, var(--indigo), var(--cyan));
      transition: width 0.35s ease;
    }

    .coach-box {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px 16px;
      font-size: 0.86rem;
      white-space: pre-wrap;
      line-height: 1.62;
      color: var(--text-soft);
    }

    /* Profile & Resume */
    .form-stack {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .form-row-2 {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
    }

    .field {
      display: flex;
      flex-direction: column;
      gap: 6px;
      font-size: 0.82rem;
      font-weight: 500;
      color: var(--text-soft);
    }

    .chip-grid {
      display: flex;
      flex-wrap: wrap;
      gap: 7px;
    }

    .chip {
      padding: 6px 12px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text-soft);
      font-size: 0.78rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.14s ease;
    }

    .chip:hover {
      border-color: var(--indigo);
    }

    .chip.selected {
      background: var(--indigo-soft);
      border-color: var(--indigo);
      color: var(--indigo);
      font-weight: 650;
    }
    [data-theme="dark"] .chip.selected { color: #e0e7ff; }

    .dropzone {
      border: 1.5px dashed var(--border-strong);
      border-radius: 11px;
      padding: 14px 16px;
      background: var(--surface-2);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 12px;
      transition: all 0.16s ease;
    }

    .dropzone.drag-over {
      border-color: var(--indigo);
      background: var(--indigo-soft);
    }

    .resume-editor {
      font-family: "Cascadia Code", "Consolas", monospace;
      font-size: 0.79rem;
      line-height: 1.5;
    }

    .resume-toolbar {
      display: flex;
      gap: 10px;
      margin: 10px 0;
      flex-wrap: wrap;
    }

    .diagnostics-box {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px;
      font-size: 0.82rem;
    }

    .ats-mini-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px 14px;
      margin: 10px 0;
    }

    .inline-add-skill {
      display: flex;
      gap: 8px;
      align-items: center;
      flex-wrap: wrap;
    }

    .inline-add-skill select {
      width: 230px;
    }

    .skill-calib-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
      gap: 12px;
    }

    .skill-calib-card {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 9px;
    }

    .skill-calib-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 8px;
    }

    .rating-dots {
      display: flex;
      gap: 5px;
    }

    .rating-btn {
      flex: 1;
      padding: 4px 0;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--muted);
      font-size: 0.75rem;
      font-weight: 600;
      cursor: pointer;
    }

    .rating-btn.active {
      background: var(--indigo);
      border-color: var(--indigo);
      color: #ffffff;
    }

    /* Skill Gap Matrix */
    .filter-pills {
      display: flex;
      gap: 6px;
      flex-wrap: wrap;
    }

    .pill {
      padding: 6px 13px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text-soft);
      font-size: 0.78rem;
      font-weight: 600;
      cursor: pointer;
    }

    .pill.active {
      background: var(--indigo);
      color: #ffffff;
      border-color: var(--indigo);
    }

    .gap-matrix {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
      gap: 14px;
    }

    .gap-card {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 11px;
      padding: 15px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .gap-card-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 8px;
    }

    .resource-links {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .resource-pill {
      font-size: 0.74rem;
      font-weight: 500;
      padding: 4px 9px;
      border-radius: 7px;
      background: var(--surface);
      border: 1px solid var(--border);
      color: var(--indigo);
      text-decoration: none;
    }

    [data-theme="dark"] .resource-pill { color: #93c5fd; }

    .resource-pill:hover {
      border-color: var(--indigo);
      text-decoration: underline;
    }

    /* Roadmap */
    .roadmap-banner {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
    }

    .timeline-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .milestone-card {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-left: 4px solid var(--indigo);
      border-radius: 11px;
      padding: 16px;
      display: flex;
      gap: 14px;
      align-items: flex-start;
      transition: all 0.16s ease;
    }

    .milestone-card.completed {
      border-left-color: var(--emerald);
      background: var(--emerald-soft);
    }

    .milestone-check {
      width: 20px;
      height: 20px;
      margin-top: 3px;
      accent-color: var(--emerald);
      cursor: pointer;
    }

    .milestone-body {
      flex: 1;
    }

    .milestone-meta {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 5px;
    }

    .milestone-tasks {
      margin: 8px 0;
      padding-left: 18px;
      font-size: 0.85rem;
      color: var(--text-soft);
    }

    .milestone-note-row {
      display: flex;
      gap: 8px;
      margin-top: 10px;
    }

    .milestone-note-input {
      padding: 6px 10px;
      font-size: 0.8rem;
    }

    .capstone-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
      gap: 16px;
    }

    .capstone-card {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 11px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .bullet-preview {
      background: var(--surface);
      border: 1px solid var(--border);
      border-left: 3px solid var(--cyan);
      padding: 10px 12px;
      font-size: 0.8rem;
      border-radius: 6px;
    }

    /* Interview Studio */
    .loop-list,
    .dsa-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .loop-item {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 14px;
    }

    .subhead {
      font-size: 0.9rem;
      margin: 18px 0 8px;
    }

    .bullet-list {
      margin: 0;
      padding-left: 18px;
      font-size: 0.84rem;
      color: var(--text-soft);
    }

    .timer-widget {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .timer-clock {
      font-family: "Cascadia Code", monospace;
      font-size: 0.98rem;
      font-weight: 700;
      padding: 5px 11px;
      background: var(--surface-2);
      border-radius: 8px;
      border: 1px solid var(--border);
    }

    .interview-studio-grid {
      display: grid;
      grid-template-columns: 330px minmax(0, 1fr);
      gap: 16px;
    }

    .question-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .question-item {
      text-align: left;
      padding: 12px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text);
      cursor: pointer;
      transition: all 0.14s ease;
    }

    .question-item:hover {
      border-color: var(--indigo);
    }

    .question-item.active {
      border-color: var(--indigo);
      background: var(--indigo-soft);
    }

    .question-workspace {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 11px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 13px;
    }

    /* Toast & Modal */
    .toast {
      position: fixed;
      bottom: 22px;
      right: 24px;
      z-index: 60;
      padding: 11px 16px;
      border-radius: 10px;
      background: #065f46;
      color: #ecfdf5;
      font-size: 0.85rem;
      font-weight: 600;
      box-shadow: var(--shadow-md);
    }

    .toast.error {
      background: #9f1239;
      color: #fff1f2;
    }

    .hidden {
      display: none !important;
    }

    .modal {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.58);
      backdrop-filter: blur(4px);
      display: grid;
      place-items: center;
      padding: 20px;
      z-index: 50;
    }

    .modal-card {
      width: 100%;
      max-width: 480px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      box-shadow: var(--shadow-md);
    }

    .modal-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .modal-header h2 {
      margin: 0;
      font-size: 1.1rem;
    }

    @media (max-width: 1100px) {
      .kpi-grid,
      .step-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
      .two-col-grid,
      .interview-studio-grid {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 780px) {
      .app-shell {
        flex-direction: column;
      }
      .sidebar {
        width: 100%;
        height: auto;
        position: static;
        border-right: none;
        border-bottom: 1px solid var(--border);
        padding: 14px;
        gap: 12px;
      }
      .nav-list {
        flex-direction: row;
        overflow-x: auto;
      }
      .nav-section-label {
        display: none;
      }
      .kpi-grid,
      .step-strip,
      .form-row-2,
      .ats-mini-grid {
        grid-template-columns: 1fr;
      }
      .content-scroll {
        padding: 16px;
      }
    }

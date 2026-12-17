STYLES = r"""  <style>
    :root {
      color-scheme: light;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
    color: #1c2a4b;
    background: #f3f5f9;
    --navy: #1c2a4b;
    --slate: #323f62;
    --bluegray: #485479;
    --lavender: #5e698f;
    --mist: #747ea6;
    --line: #e0e4ee;
    }
    * { box-sizing: border-box; }
    body { margin: 0; min-height: 100vh; }
    header {
    background: linear-gradient(115deg, var(--navy), var(--slate));
      color: white;
    padding: 22px 32px;
    }
    .topbar-inner {
    max-width: 1600px;
    margin: 0 auto;
    display: flex;
    align-items: center;
    gap: 16px;
    }
    .brand-mark {
    width: 48px;
    height: 48px;
    display: grid;
    place-items: center;
    flex: 0 0 auto;
    border: 1px solid #ffffff36;
    border-radius: 15px;
    background: #ffffff14;
    color: white;
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: .04em;
    }
    header h1 { margin: 0 0 4px; font-size: clamp(1.35rem, 2.4vw, 1.85rem); }
    header p { margin: 0; color: #e0e4ef; font-size: .96rem; }
    .service-pill {
    display: flex;
    align-items: center;
    gap: 9px;
    margin-left: auto;
    padding: 9px 14px;
    border: 1px solid #ffffff35;
    border-radius: 999px;
    color: #f3f4f8;
    font-size: .9rem;
    }
    .service-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--mist); }
    .app-layout {
    width: min(100% - 64px, 1600px);
    min-height: calc(100vh - 92px);
    margin: 0 auto;
    display: grid;
    grid-template-columns: 248px minmax(0, 1fr);
    gap: 30px;
    align-items: start;
    }
    .sidebar {
    position: sticky;
    top: 24px;
    margin-top: 26px;
    min-height: 520px;
    padding: 22px 14px;
    display: flex;
    flex-direction: column;
    border-radius: 18px;
    background: var(--navy);
    color: white;
    box-shadow: 0 18px 42px #1c2a4b20;
    }
    .sidebar-label {
    margin: 4px 10px 12px;
    color: #c4cada;
    font-size: .72rem;
    font-weight: 700;
    letter-spacing: .12em;
    }
    nav { display: grid; gap: 7px; }
    button, input, select, textarea { font: inherit; }
    button {
    border: 0;
    border-radius: 9px;
    padding: 11px 15px;
    cursor: pointer;
    background: #eaedf4;
    color: var(--navy);
    font-weight: 650;
    transition: background .15s ease, transform .15s ease, box-shadow .15s ease;
    }
    button:hover { transform: translateY(-1px); }
    button:disabled { opacity: .55; cursor: not-allowed; }
    nav button {
    display: flex;
    align-items: center;
    gap: 12px;
    width: 100%;
    min-height: 48px;
    padding: 11px 12px;
    border-radius: 10px;
    background: transparent;
    color: #e1e4ed;
    text-align: left;
    }
    nav button:hover { background: #ffffff12; }
    nav button.active {
    background: var(--bluegray);
    color: white;
    box-shadow: inset 3px 0 var(--mist);
    }
    .nav-icon {
    width: 27px;
    height: 27px;
    display: grid;
    place-items: center;
    border: 1px solid #ffffff35;
    border-radius: 8px;
    color: #e0e4ef;
    font-size: .72rem;
    font-weight: 700;
    }
    nav button.active .nav-icon { background: #ffffff1a; border-color: #ffffff50; }
    .sidebar-footer {
    display: flex;
    align-items: center;
    gap: 11px;
    margin: auto 4px 0;
    padding: 17px 8px 2px;
    border-top: 1px solid #ffffff25;
    }
    .sidebar-avatar {
    width: 36px;
    height: 36px;
    display: grid;
    place-items: center;
    border-radius: 11px;
    background: var(--lavender);
    font-size: .8rem;
    font-weight: 800;
    }
    .sidebar-footer strong { display: block; font-size: .86rem; }
    .sidebar-footer span { color: #c4cada; font-size: .76rem; }
    main { min-width: 0; margin: 0; padding: 26px 0 42px; }
    #notice { margin: 0 0 16px; padding: 12px 15px; border-radius: 10px; }
    #notice:empty { display: none; }
    #notice.error { color: #8c2525; background: #fff0ef; border: 1px solid #f3ceca; }
    #notice.success { color: #205a39; background: #eaf8ef; border: 1px solid #ccebd7; }
    .panel, .card {
    background: white;
    border: 1px solid var(--line);
    border-radius: 16px;
    box-shadow: 0 8px 28px #1c2a4b0d;
    }
    .panel { min-height: calc(100vh - 144px); padding: clamp(24px, 3.2vw, 42px); }
    .card { padding: 20px; margin: 12px 0; background: #f8f9fc; }
    #prompt-summary { white-space: pre-line; line-height: 1.55; }
    .view[hidden], [hidden] { display: none !important; }
    h2 { margin: 0 0 18px; color: var(--navy); font-size: clamp(1.35rem, 2vw, 1.7rem); }
    h3 { margin: 0 0 10px; font-size: 1rem; }
    label { display: block; margin: 12px 0 7px; font-weight: 650; color: var(--slate); }
    input, select, textarea {
    width: 100%;
    min-height: 46px;
    padding: 11px 13px;
    border: 1px solid #d1d7e4;
    border-radius: 9px;
    background: white;
    color: var(--navy);
    outline: none;
    }
    input:focus, select:focus, textarea:focus {
    border-color: var(--lavender);
    box-shadow: 0 0 0 3px #5e698f24;
    }
    textarea { min-height: 190px; resize: vertical; }
    input[type="checkbox"] { width: 18px; min-height: 18px; margin-right: 9px; accent-color: var(--bluegray); }
    input[type="range"] { min-height: 24px; padding: 0; accent-color: var(--bluegray); }
    .grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; }
    .actions { display: flex; flex-wrap: wrap; align-items: center; gap: 11px; margin-top: 20px; }
    .muted { color: var(--lavender); font-size: .94rem; line-height: 1.55; }
    button.primary { background: var(--slate); color: white; }
    button.primary:hover { background: var(--bluegray); box-shadow: 0 5px 14px #1c2a4b26; }
    button.secondary { background: white; border: 1px solid #cfd5e3; color: var(--slate); }
    button.secondary:hover { background: #f3f5f9; }
    .challenge-header { display: flex; justify-content: space-between; gap: 24px; align-items: start; }
    .challenge-progress { width: min(280px, 100%); }
    .challenge-progress strong, .challenge-progress span { display: block; }
    .challenge-progress progress { display: block; width: 100%; height: 12px; margin: 8px 0; accent-color: #24765a; }
    .challenge-tabs { display: flex; gap: 6px; border-bottom: 1px solid var(--line); margin: 20px 0; }
    .challenge-tabs button { border-radius: 0; background: transparent; border-bottom: 3px solid transparent; }
    .challenge-tabs button.active { border-bottom-color: #24765a; color: #15583f; }
    .challenge-meta { color: #24765a; font-weight: 700; font-size: .88rem; }
    #challenge-answer { min-height: 260px; font-family: Consolas, monospace; line-height: 1.5; tab-size: 4; }
    .CodeMirror { height: 300px; border: 1px solid #d1d7e4; border-radius: 6px; font-family: Consolas, monospace; font-size: .95rem; line-height: 1.5; }
    .CodeMirror-focused { border-color: var(--lavender); box-shadow: 0 0 0 3px #5e698f24; }
    .CodeMirror-scroll { min-width: 0; }
    .challenge-result { border-left: 3px solid #24765a; padding: 4px 16px; margin-top: 20px; overflow-wrap: anywhere; }
    .challenge-result.incorrect { border-left-color: #bf7126; }
    .challenge-result pre, .challenge-history pre { white-space: pre-wrap; overflow-wrap: anywhere; }
    .challenge-history details { border-bottom: 1px solid var(--line); padding: 14px 0; }
    .challenge-history summary { cursor: pointer; font-weight: 650; }
    .draft-item { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; padding: 14px 0; border-bottom: 1px solid var(--line); }
    .draft-item strong { overflow-wrap: anywhere; }
    @media (max-width: 700px) { .challenge-header { flex-direction: column; } }
    #chat-view { display: flex; flex-direction: column; }
    #chat-view[hidden] { display: none !important; }
    .chat-toolbar { display: flex; align-items: end; justify-content: space-between; gap: 20px; }
    .chat-prompt { width: min(440px, 60%); }
    .history-warning { margin: 0 0 16px; padding: 10px 12px; border-left: 3px solid #aa6b14; background: #fff7e6; color: #70480f; font-size: .9rem; line-height: 1.5; }
    .history-toolbar { display: flex; align-items: end; gap: 10px; margin-top: 12px; }
    .history-toolbar label { margin-top: 0; }
    .history-toolbar > div { flex: 1; min-width: 0; }
    .history-toolbar button { min-height: 46px; }
    #messages {
    flex: 1;
    min-height: 45vh;
    max-height: 58vh;
    overflow-y: auto;
    margin: 22px 0 16px;
    padding: 18px 12px;
    border: 1px solid #e7eaf1;
    border-radius: 13px;
    background: #fafbfc;
    }
    .welcome-message { display: grid; place-content: center; min-height: 38vh; text-align: center; color: var(--lavender); }
    .welcome-mark { margin: 0 auto 13px; font-size: 2rem; }
    .welcome-message h2 { margin: 0 0 8px; font-size: 1.4rem; }
    .welcome-message p { margin: 0; }
    .message { max-width: 82%; padding: 15px 18px; border-radius: 14px; margin: 12px 0; }
    .message.user { margin-left: auto; background: #eaedf4; }
    .message.assistant { margin-right: auto; border: 1px solid #e2e6ef; background: white; }
    .message > strong { display: block; font-size: .82rem; color: var(--lavender); margin-bottom: 9px; }
    .message .content { overflow-wrap: anywhere; line-height: 1.7; }
    .markdown-table { max-width: 100%; overflow-x: auto; margin: 12px 0 16px; }
    .markdown-table table { border-collapse: collapse; width: 100%; }
    .markdown-table th, .markdown-table td {
      border: 1px solid var(--line);
      padding: 8px 12px;
      text-align: left;
      vertical-align: top;
      min-width: 100px;
    }
    .markdown-table th { background: #f3f5f9; color: var(--navy); }
    .message .content h1, .message .content h2, .message .content h3 {
      margin: 18px 0 9px;
      color: var(--navy);
      line-height: 1.3;
    }
    .message .content h1 { font-size: 1.35rem; }
    .message .content h2 { font-size: 1.2rem; }
    .message .content h3 { font-size: 1.05rem; }
    .message .content p { margin: 8px 0 14px; }
    .message .content ul, .message .content ol { margin: 8px 0 16px; padding-left: 25px; }
    .message .content li { margin: 5px 0; padding-left: 3px; }
    .message .content li::marker { color: var(--lavender); }
    .message .content strong { color: var(--navy); font-weight: 750; }
    .message .content em { color: var(--bluegray); }
    .message .content code {
      padding: 2px 6px;
      border-radius: 5px;
      background: #eaedf4;
      color: var(--slate);
      font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    }
    .message .content pre {
      overflow-x: auto;
      padding: 14px;
      border: 1px solid var(--line);
      border-radius: 9px;
      background: #f3f5f9;
    }
    .message .content pre code { padding: 0; background: transparent; }
    .message .content blockquote {
      margin: 12px 0;
      padding: 2px 14px;
      border-left: 3px solid var(--mist);
      color: var(--bluegray);
    }
    .message .content a { color: var(--bluegray); text-decoration-thickness: 1px; }
    .chat-form { display: flex; gap: 10px; margin-top: 0; }
    .chat-form input { flex: 1; }
    .chat-form input { min-height: 54px; font-size: 1rem; }
    .chat-form button { min-width: 112px; }
    .check-row { display: flex; align-items: center; margin: 14px 0; }
    .check-row label { display: inline; margin: 0; }
    .result {
    min-height: 170px;
    padding: 18px;
    border: 1px solid #e2e6ef;
    border-radius: 12px;
    background: #fafbfc;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    line-height: 1.6;
    }
    .playground-metrics {
      margin-top: 24px;
      padding: 20px;
      border-top: 3px solid #33796d;
      background: #edf4f2;
    }
    .playground-metrics[hidden] { display: none; }
    .playground-metrics h3 { margin: 0 0 4px; font-size: 1.05rem; }
    .playground-metrics p { margin: 0; color: #485e5b; font-size: .85rem; line-height: 1.5; }
    .metrics-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 18px 24px;
      margin: 20px 0 0;
    }
    .metrics-grid div { min-width: 0; }
    .metrics-grid dt { color: #485e5b; font-size: .82rem; font-weight: 600; }
    .metrics-grid dd { margin: 6px 0 0; color: var(--navy); font-size: 1.1rem; font-weight: 750; overflow-wrap: anywhere; }
    .metrics-grid .metric-cost { grid-column: span 2; }
    .metrics-grid .metric-cost dd { color: #176557; }
    @media (max-height: 700px) and (min-width: 681px) {
    header { padding-top: 14px; padding-bottom: 14px; }
    .app-layout { min-height: calc(100vh - 70px); }
    .sidebar { min-height: calc(100vh - 104px); margin-top: 16px; padding: 16px 12px; }
    main { padding-top: 16px; padding-bottom: 18px; }
    .panel { min-height: calc(100vh - 106px); padding: 20px; }
    #messages { min-height: 27vh; max-height: 35vh; margin: 12px 0; padding: 10px; }
    .welcome-message { min-height: 25vh; }
    }
    @media (max-width: 900px) {
    .app-layout { grid-template-columns: 205px minmax(0, 1fr); gap: 20px; }
    .sidebar { padding: 18px 10px; }
    .panel { padding: 24px; }
    }
    @media (max-width: 680px) {
    header { padding: 17px 18px; }
    .brand-mark { width: 42px; height: 42px; border-radius: 12px; }
    .service-pill { display: none; }
    .app-layout { width: min(100% - 28px, 600px); display: block; }
    .sidebar { position: static; min-height: auto; margin-top: 14px; padding: 10px; border-radius: 13px; }
    .sidebar-label, .sidebar-footer { display: none; }
    nav { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 4px; }
    nav button { flex: 1; justify-content: center; gap: 7px; min-height: 44px; padding: 8px 6px; font-size: .86rem; }
    .nav-icon { display: none; }
    main { padding: 14px 0 28px; }
    .panel { min-height: calc(100vh - 205px); padding: 18px; border-radius: 13px; }
    .grid { grid-template-columns: 1fr; gap: 4px; }
    .chat-toolbar { align-items: stretch; flex-direction: column; gap: 8px; }
    .history-toolbar { flex-wrap: wrap; }
    .history-toolbar > div { flex-basis: 100%; }
    .chat-prompt { width: 100%; }
    .chat-toolbar .actions { margin-top: 0; }
    #messages { min-height: 30vh; max-height: 40vh; margin-top: 15px; padding: 12px 8px; }
    .welcome-message { min-height: 27vh; }
    .message { max-width: 96%; padding: 12px 14px; }
    .chat-form { align-items: stretch; }
    .chat-form button { min-width: 86px; padding: 10px; }
    .actions button { flex: 1; }
    }
    @media (max-width: 390px) {
    nav button { font-size: .78rem; }
    .chat-form { flex-direction: column; }
    .chat-form button { width: 100%; }
    .metrics-grid { grid-template-columns: 1fr 1fr; gap: 18px 12px; }
    }
  .study-layout { display: grid; grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); gap: 24px; align-items: start; }
  .study-views { display: flex; flex-wrap: wrap; gap: 4px; border-bottom: 1px solid #dce2ec; margin-bottom: 16px; }
  .study-views button { border: 0; border-bottom: 2px solid transparent; border-radius: 0; background: transparent; color: var(--navy); min-height: 44px; padding: 8px 14px; }
  .study-views button[aria-selected="true"] { background: #edf5f2; border-color: #22735c; color: #174e34; }
  .study-calendar-heading { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; }
  .study-calendar-heading h3 { margin: 0; }
  .study-tools { border-inline-start: 1px solid #dce2ec; padding-inline-start: 20px; min-width: 0; }
  .study-toolbar { display: grid; grid-template-columns: 44px minmax(0, 1fr) 44px; align-items: center; gap: 6px; text-align: center; }
  .study-toolbar h3 { margin: 0; }
  .study-toolbar button { min-height: 44px; padding: 0; font-size: 1.25rem; }
  .study-grid { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 4px; margin: 10px 0; text-align: center; }
  .study-grid .study-day { display: grid; grid-template-rows: 1fr 1fr; place-items: center; height: 54px; border: 1px solid #dce2ec; border-radius: 6px; background: #f3f5f9; color: var(--navy); padding: 4px 2px; font-variant-numeric: tabular-nums; }
  .study-grid .study-day[data-studied] { background: #d7eee3; border-color: #9dcab2; color: #174e34; font-weight: 750; }
  .study-day-time { font-size: .73rem; font-weight: 500; line-height: 1; text-align: center; }
  .study-day[aria-current="date"] .study-day-number { text-decoration: underline; text-underline-offset: 3px; }
  .study-grid .study-day[data-planned] { position: relative; border-style: dashed; border-color: #ad6417; }
  .study-grid .study-day[data-planned]::after { content: ""; position: absolute; bottom: 3px; inset-inline-end: 4px; width: 5px; height: 5px; border-radius: 50%; background: #ad6417; }
  .study-grid .study-day[aria-pressed="true"] { box-shadow: inset 0 0 0 2px var(--navy); }
  .study-key { display: flex; flex-wrap: wrap; gap: 12px; font-size: .85rem; }
  .study-key span::before { content: ""; display: inline-block; width: .75rem; height: .75rem; margin-right: 5px; background: #f3f5f9; border: 1px solid #dce2ec; border-radius: 3px; }
  .study-key .studied::before { background: #d7eee3; border-color: #9dcab2; }
  .study-key .planned::before { background: #fff3df; border: 1px dashed #ad6417; }
  .study-planned { margin-top: 12px; padding-top: 10px; border-top: 1px solid #dce2ec; }
  .study-planned h4 { margin: 0 0 6px; }
  .study-planned ul { display: grid; gap: 6px; margin: 0; padding: 0; list-style: none; overflow-wrap: anywhere; }
  .study-planned li { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 4px 8px; padding: 6px 0; }
  .study-planned small { display: block; }
  .study-heading { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px; margin-bottom: 16px; }
  .study-heading h2 { margin: 0; }
  .study-stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(150px, 100%), 1fr)); gap: 8px; margin: 0 0 18px; }
  .study-stats div { background: #edf5f2; border-radius: 6px; border-left: 3px solid #22735c; padding: 12px; }
  .study-stats div:nth-child(2) { border-color: #9c671b; background: #fbf3e5; }
  .study-stats div:nth-child(3) { border-color: #366fa1; background: #edf4fa; }
  .study-stats dt { font-size: .86rem; }
  .study-stats dd { margin: 3px 0 0; font-size: 1.4rem; font-weight: 750; color: var(--navy); }
  .study-goals { padding-block: 4px 16px; margin-bottom: 16px; border-bottom: 1px solid #dce2ec; }
  .study-goals h3 { margin: 0 0 10px; }
  .study-goal-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(150px, 100%), 1fr)); gap: 12px; margin-bottom: 10px; }
  .study-goal-grid p { margin: 3px 0; font-size: .86rem; }
  .study-goal-grid progress { display: block; width: 100%; height: 8px; accent-color: #247962; }
  .study-goal-grid progress[hidden] { display: none; }
  .study-goal-form { display: flex; flex-wrap: wrap; align-items: end; gap: 8px 12px; margin-top: 8px; }
  .study-goal-form input { width: 8rem; }
  .study-charts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; margin-bottom: 22px; padding-block: 4px 18px; border-bottom: 1px solid #dce2ec; }
  .study-charts h3, .study-calendar-title { margin: 0 0 10px; }
  .study-chart-list { display: grid; gap: 8px; margin: 0; padding: 0; list-style: none; max-height: 16rem; overflow: auto; }
  .study-chart-line { display: flex; align-items: baseline; justify-content: space-between; gap: 6px; font-size: .87rem; }
  .study-chart-line span:first-child { overflow-wrap: anywhere; min-width: 0; }
  .study-chart-line span:last-child { white-space: nowrap; }
  .study-chart-track { height: 6px; margin-top: 4px; background: #edf1f5; border-radius: 3px; overflow: hidden; }
  .study-chart-bar { height: 100%; background: #247962; border-radius: inherit; }
  .study-content-layout { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(145px, 100%), 1fr)); gap: 12px; align-items: center; }
  .study-donut { display: grid; place-items: center; aspect-ratio: 1; width: min(100%, 174px); margin-inline: auto; border-radius: 50%; }
  .study-donut-total { display: grid; place-items: center; text-align: center; width: 70%; aspect-ratio: 1; border-radius: 50%; background: #fff; color: var(--navy); font-size: .95rem; }
  .study-content-label { display: flex; align-items: baseline; gap: 6px; }
  .study-content-swatch { display: inline-block; flex: 0 0 9px; height: 9px; border-radius: 2px; }
  .study-form { display: grid; gap: 12px; }
  .study-form h3 { margin: 0; }
  .study-form input { width: 100%; min-width: 0; }
  .study-assistant { margin-bottom: 16px; padding: 10px 0 14px; border-bottom: 1px solid #dce2ec; }
  .study-assistant summary { font-weight: 750; color: var(--navy); }
  .study-assistant form { margin-top: 10px; }
  .study-assistant textarea { width: 100%; min-height: 84px; }
  .study-assistant p { margin: 0; font-size: .85rem; }
  .study-form [data-celebrate] { color: #174e34; background: #e2f5eb; border-left: 3px solid #22735c; border-radius: 6px; margin: 0; padding: 10px 12px; font-weight: 650; }
  .study-day-heading { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-top: 16px; }
  .study-day-heading h3, .study-day-heading p { margin: 0; }
  .study-agenda { border-top: 1px solid #dce2ec; margin-top: 14px; padding-top: 4px; }
  .study-entries { overflow-wrap: anywhere; }
  .study-entries .trail-period { display: block; font-variant-numeric: tabular-nums; }
  .study-entries .actions { margin-top: 6px; }
  .pomodoro { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 24px; padding-block: 4px 16px; margin-bottom: 20px; border-bottom: 1px solid #dce2ec; }
  .pomodoro h3 { margin: 0 0 4px; }
  .pomodoro-clock { display: inline-block; min-width: 5ch; font-size: 2rem; font-variant-numeric: tabular-nums; font-weight: 750; color: var(--navy); }
  .pomodoro .actions { margin: 0; }
  .pomodoro-settings { flex-basis: 100%; }
  .pomodoro-settings fieldset { display: flex; flex-wrap: wrap; align-items: end; gap: 8px 12px; border: 0; padding: 0; margin: 0; }
  .pomodoro-settings input { width: 7rem; }
  .pomodoro-status { flex-basis: 100%; margin: 0; }
  @media (max-width: 950px) { .study-tools { border-inline-start: 0; padding-inline-start: 0; border-top: 1px solid #dce2ec; padding-top: 14px; } }
  @media (max-width: 520px) {
    .study-grid .study-day { height: 42px; }
    .study-grid .study-day-time { display: none; }
    .study-grid .study-day-compact { font-size: .63rem; }
  }
  @media (min-width: 521px) { .study-grid .study-day-compact { display: none; } }
  .trail-timeline { margin: 0; padding: 0; list-style: none; }
  .trail-timeline li { position: relative; border-left: 2px solid #c8ded5; padding: 0 0 20px 20px; overflow-wrap: anywhere; }
  .trail-timeline li::before { content: ""; position: absolute; top: .34rem; left: -6px; width: 10px; height: 10px; border-radius: 50%; background: #247962; }
  .trail-timeline li:last-child { padding-bottom: 4px; }
  .trail-timeline h4 { margin: 4px 0; color: var(--navy); font-size: 1.05rem; }
  .trail-timeline p { margin: 4px 0; }
  .trail-period { color: #17624d; font-size: .88rem; font-weight: 650; }
  .trail-timeline .actions { margin-top: 8px; }
  .trail-heading { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 12px; }
  .trail-heading h2, .trail-heading h3 { margin: 0; overflow-wrap: anywhere; }
  .trail-layout { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2fr); gap: 20px; align-items: start; }
  .trail-workspace { border-inline-start: 1px solid #dce2ec; padding-inline-start: 20px; min-width: 0; }
  .trail-group + .trail-group, .trail-section { margin-top: 18px; padding-top: 14px; border-top: 1px solid #dce2ec; }
  .trail-list { list-style: none; display: grid; gap: 4px; padding: 0; margin: 0; }
  .trail-list button { display: grid; width: 100%; gap: 4px; text-align: start; background: transparent; padding: 8px; border: 1px solid transparent; border-radius: 6px; color: var(--navy); overflow-wrap: anywhere; }
  .trail-list button:hover { background: #f3f5f9; }
  .trail-list button[aria-pressed="true"] { background: #edf5f2; border-color: #9dcab2; }
  .trail-list small { font-weight: 400; }
  .trail-meta, .trail-actions { margin: 0 0 12px; }
  .trail-progress { display: block; width: 100%; max-width: 22rem; height: 8px; margin-bottom: 12px; accent-color: #247962; }
  .trail-task-editor { margin-top: 14px; }
  .trail-task-editor h4 { margin: 10px 0 0; }
  @media (max-width: 760px) {
    .trail-layout { grid-template-columns: minmax(0, 1fr); }
    .trail-workspace { border-inline-start: 0; padding-inline-start: 0; border-top: 1px solid #dce2ec; padding-top: 16px; }
  }
  .trail-task-label { display: flex; align-items: baseline; gap: 8px; }
  .trail-task-label input { width: auto; }
  .trail-task-label span { overflow-wrap: anywhere; }
  @media (max-width: 950px) { .study-layout { grid-template-columns: minmax(0, 1fr); } }
  @media (max-width: 600px) { .study-charts { grid-template-columns: minmax(0, 1fr); } }
  </style>
"""

HTML_PAGE = r"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Tutor de IA &amp; Machine Learning</title>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css">
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/python/python.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/javascript/javascript.min.js"></script>
  <style>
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
  </style>
</head>
<body>
  <header>
    <div class="topbar-inner">
    <div class="brand-mark" aria-hidden="true">IA</div>
    <div>
      <h1>Tutor de IA &amp; Machine Learning</h1>
      <p>Aprenda no seu ritmo, com respostas guiadas por IA.</p>
    </div>
    <div class="service-pill"><span class="service-dot"></span>DeepSeek</div>
    </div>
  </header>
  <div class="app-layout">
    <aside class="sidebar">
    <div class="sidebar-label">MENU PRINCIPAL</div>
    <nav aria-label="Seções">
      <button class="active" data-view="chat-view"><span class="nav-icon" aria-hidden="true">01</span>Chat</button>
      <button data-view="config-view"><span class="nav-icon" aria-hidden="true">02</span>Configuração do prompt</button>
      <button data-view="playground-view"><span class="nav-icon" aria-hidden="true">03</span>Playground</button>
      <button data-view="challenge-view"><span class="nav-icon" aria-hidden="true">04</span>Desafios</button>
    </nav>
    <div class="sidebar-footer">
      <div class="sidebar-avatar" aria-hidden="true">IA</div>
      <div><strong>Seu tutor</strong><span>Pronto para ajudar</span></div>
    </div>
    </aside>
    <main>
    <div id="notice" role="status" aria-live="polite"></div>

    <section id="chat-view" class="view panel">
      <p class="history-warning">Histórico compartilhado: qualquer visitante pode consultar e excluir estas conversas. Não envie dados sensíveis.</p>
      <div class="chat-toolbar">
        <div class="chat-prompt">
          <label for="active-prompt">Prompt ativo</label>
          <select id="active-prompt"></select>
        </div>
        <div class="actions">
          <button id="clear-chat" class="secondary" type="button">Nova conversa</button>
        </div>
        </div>
      <div id="history-toolbar" class="history-toolbar">
        <div>
          <label for="conversation-select">Conversas recentes</label>
          <select id="conversation-select"><option value="">Nova conversa</option></select>
        </div>
        <button id="delete-conversation" class="secondary" type="button" disabled>Excluir</button>
      </div>
      <div id="messages" aria-live="polite">
        <div id="welcome-message" class="welcome-message">
          <div class="welcome-mark" aria-hidden="true">✦</div>
          <h2>Como posso ajudar?</h2>
          <p>Faça uma pergunta sobre IA ou Machine Learning para começar.</p>
        </div>
      </div>
      <form id="chat-form" class="chat-form">
        <input id="chat-message" maxlength="8000" placeholder="Escreva sua pergunta sobre IA..." required>
        <button id="send-chat" class="primary" type="submit">Enviar</button>
      </form>
    </section>

    <section id="challenge-view" class="view panel" hidden>
      <div class="challenge-header">
        <div><h2>Desafios diários</h2><p class="muted">Pratique, receba feedback e acompanhe seu progresso.</p></div>
        <div class="challenge-progress" aria-live="polite">
          <strong id="challenge-level">Nível 1</strong>
          <progress id="challenge-progress" max="100" value="0" aria-label="Progresso até o próximo nível"></progress>
          <span id="challenge-xp" class="muted">0 / 100 XP</span>
        </div>
      </div>
      <p class="history-warning">Atividades concluídas e progresso são compartilhados. Rascunhos ficam neste navegador. Não envie dados sensíveis.</p>
      <div class="challenge-tabs" role="tablist" aria-label="Desafios">
        <button id="challenge-daily-tab" class="active" type="button" role="tab" aria-selected="true" aria-controls="challenge-daily">Desafio do dia</button>
        <button id="challenge-drafts-tab" type="button" role="tab" aria-selected="false" aria-controls="challenge-drafts">Rascunhos</button>
        <button id="challenge-history-tab" type="button" role="tab" aria-selected="false" aria-controls="challenge-history">Exercícios resolvidos</button>
      </div>
      <div id="challenge-daily" role="tabpanel" aria-labelledby="challenge-daily-tab">
        <label for="challenge-subject">Tema</label>
        <select id="challenge-subject"><option value="python">Python</option><option value="javascript">JavaScript</option><option value="ia">Inteligência artificial</option></select>
        <p id="challenge-date" class="challenge-meta"></p>
        <h3 id="challenge-title">Carregando desafio...</h3>
        <p id="challenge-description"></p>
        <form id="challenge-form">
          <label for="challenge-answer">Sua resposta</label>
          <textarea id="challenge-answer" maxlength="12000" spellcheck="false"></textarea>
          <div class="actions"><button id="review-challenge" class="primary" type="submit">Revisar atividade</button><button id="refresh-challenge" class="secondary" type="button">Atualizar desafio</button><button id="today-challenge" class="secondary" type="button" hidden>Desafio de hoje</button></div>
        </form>
        <div id="challenge-feedback" class="challenge-result" aria-live="polite" hidden></div>
      </div>
      <div id="challenge-drafts" class="challenge-history" role="tabpanel" aria-labelledby="challenge-drafts-tab" hidden></div>
      <div id="challenge-history" class="challenge-history" role="tabpanel" aria-labelledby="challenge-history-tab" hidden></div>
    </section>

    <section id="config-view" class="view panel" hidden>
      <h2>Prompts compartilhados</h2>
      <p class="muted">Os prompts são compartilhados com os visitantes deste app, que podem criá-los e editá-los.</p>
      <div class="grid">
        <div>
          <label for="config-prompt">Prompt ativo</label>
          <select id="config-prompt"></select>
        </div>
        <div id="prompt-summary" class="card" aria-live="polite"></div>
        </div>
      <div class="actions">
        <button id="refresh-prompts" class="secondary" type="button">Atualizar prompts</button>
        <button id="add-prompt" class="primary" type="button">Adicionar novo prompt</button>
        <button id="edit-prompt" class="secondary" type="button">Editar prompt ativo</button>
      </div>

      <form id="prompt-form" class="card" hidden>
        <h3 id="form-title">Adicionar novo prompt</h3>
        <div class="grid">
          <div>
            <label for="prompt-name">Nome do prompt</label>
            <input id="prompt-name" maxlength="80" required>
          </div>
          <div>
            <label for="prompt-description">Dados/descrição</label>
            <input id="prompt-description" maxlength="500">
          </div>
          </div>
        <label for="prompt-instructions">Instrução do prompt</label>
        <textarea id="prompt-instructions" maxlength="20000" required></textarea>
        <div class="grid">
          <div>
            <label for="model-version">Versão do modelo</label>
            <select id="model-version">
              <option value="deepseek-flash">deepseek-flash</option>
              <option value="deepseek-v4-pro">deepseek-v4-pro</option>
            </select>
          </div>
          <div>
            <label for="max-tokens">Tokens máximos por resposta</label>
            <input id="max-tokens" type="number" min="1" max="65536" step="256" required>
          </div>
          </div>
        <div class="check-row">
          <input id="thinking-enabled" type="checkbox">
          <label for="thinking-enabled">Ativar thinking</label>
          </div>
        <label for="temperature">Temperatura: <span id="temperature-value">0.7</span></label>
        <input id="temperature" type="range" min="0" max="2" step="0.1" value="0.7">
        <p class="muted">Com thinking ligado, o DeepSeek ignora a temperatura.</p>
        <div class="grid">
          <div>
            <label for="reference-count">Quantidade de referências</label>
            <input id="reference-count" type="number" min="0" max="100" step="1" required>
          </div>
        </div>
        <div class="actions">
          <button class="primary" type="submit">Salvar</button>
          <button id="cancel-prompt" class="secondary" type="button">Cancelar</button>
        </div>
      </form>
    </section>

    <section id="playground-view" class="view panel" hidden>
      <h2>Teste seus prompts</h2>
      <div class="grid">
        <div>
          <label for="playground-prompt">Selecionar prompt</label>
          <select id="playground-prompt"></select>
        </div>
        <div>
          <label for="playground-message">Digite uma mensagem</label>
          <input id="playground-message" maxlength="8000" placeholder="Escreva uma mensagem de teste">
        </div>
        </div>
      <div class="actions">
        <button id="run-playground" class="primary" type="button">Executar teste</button>
        </div>
      <h3>Resposta</h3>
      <div id="playground-result" class="result"></div>
      <section id="playground-metrics" class="playground-metrics" hidden aria-labelledby="metrics-title">
        <h3 id="metrics-title">Métricas da execução</h3>
        <p>O custo estimado usa a tarifa de pico da DeepSeek.</p>
        <dl class="metrics-grid">
          <div class="metric-cost"><dt>Custo estimado</dt><dd id="metric-cost"></dd></div>
          <div><dt>Tempo de resposta</dt><dd id="metric-response-time"></dd></div>
          <div><dt>Total de tokens</dt><dd id="metric-total-tokens"></dd></div>
          <div><dt>Tokens de entrada</dt><dd id="metric-prompt-tokens"></dd></div>
          <div><dt>Tokens de saída</dt><dd id="metric-completion-tokens"></dd></div>
          <div><dt>Caracteres da resposta</dt><dd id="metric-characters"></dd></div>
        </dl>
      </section>
    </section>
    </main>
  </div>
  <script>
    const $ = (selector) => document.querySelector(selector);
    const state = { prompts: [], activeName: "Padrão", editingName: null, history: [], conversationId: null };
    const challengeState = { current: null, drafts: {}, loadVersion: 0, busy: false };
    const notice = $("#notice");
    const draftPrefix = "tutor.challengeDraft.";
    let restoringChallengeAnswer = false;
    const challengeEditor = window.CodeMirror ? CodeMirror.fromTextArea($("#challenge-answer"), {
      lineNumbers: true,
      mode: "python",
      indentUnit: 4,
      lineWrapping: false,
      readOnly: "nocursor",
      extraKeys: { Tab: false },
    }) : null;
    if (challengeEditor) {
      challengeEditor.getInputField().setAttribute("aria-label", "Sua resposta");
      challengeEditor.on("beforeChange", (editor, change) => {
        const selected = editor.getRange(change.from, change.to);
        if (editor.getValue().length - selected.length + change.text.join("\n").length > 12000) change.cancel();
      });
      challengeEditor.on("change", (editor) => {
        editor.save();
        $("#challenge-answer").dispatchEvent(new Event("input"));
      });
    }

    function setChallengeAnswer(value) {
      restoringChallengeAnswer = true;
      try {
        if (challengeEditor) challengeEditor.setValue(value);
        else $("#challenge-answer").value = value;
      } finally {
        restoringChallengeAnswer = false;
      }
    }

    function setChallengeAnswerDisabled(disabled) {
      $("#challenge-answer").disabled = disabled;
      if (challengeEditor) challengeEditor.setOption("readOnly", disabled ? "nocursor" : false);
    }

    function showNotice(message, isError = false) {
      notice.textContent = message;
      notice.className = message ? (isError ? "error" : "success") : "";
    }

    async function request(url, options = {}) {
      const response = await fetch(url, {
        ...options,
        headers: { "Content-Type": "application/json", ...(options.headers || {}) },
      });
      const body = await response.json().catch(() => ({}));
      if (!response.ok) {
        throw new Error(body.detail || `Falha na solicitação (${response.status}).`);
      }
      return body;
    }

    function resetConversation() {
      state.history = [];
      state.conversationId = null;
      $("#messages").replaceChildren();
      $("#conversation-select").value = "";
      $("#delete-conversation").disabled = true;
    }

    async function refreshHistory() {
      const conversations = await request("/api/conversations");
      const select = $("#conversation-select");
      select.replaceChildren(new Option("Nova conversa", ""));
      for (const conversation of conversations) {
        select.add(new Option(conversation.title, conversation._id));
      }
      select.value = state.conversationId || "";
      $("#delete-conversation").disabled = !state.conversationId;
    }

    function setChatBusy(busy) {
      $("#send-chat").disabled = busy;
      $("#clear-chat").disabled = busy;
      $("#conversation-select").disabled = busy;
      $("#delete-conversation").disabled = busy || !state.conversationId;
      $("#active-prompt").disabled = busy;
    }

    function updateSelect(select, selectedName) {
      select.replaceChildren();
      for (const profile of state.prompts) {
        const option = document.createElement("option");
        option.value = profile.name;
        option.textContent = profile.name;
        select.append(option);
      }
      select.value = state.prompts.some((profile) => profile.name === selectedName)
        ? selectedName
        : "Padrão";
    }

    function renderSummary() {
      const profile = state.prompts.find((item) => item.name === state.activeName);
      const summary = $("#prompt-summary");
      if (!profile) {
        summary.textContent = "Selecione um prompt.";
        return;
      }
      summary.textContent = `${profile.description || "Sem descrição."}\nModelo: ${profile.model_version}\nThinking: ${profile.thinking_enabled ? "Ativado" : "Desativado"}\nTemperatura: ${profile.temperature}\nReferências: ${profile.reference_count}\nTokens máximos: ${profile.max_tokens}`;
      $("#edit-prompt").disabled = profile.name === "Padrão";
    }

    async function refreshPrompts() {
      const oldName = state.activeName;
      state.prompts = await request("/api/prompts");
      if (!state.prompts.some((profile) => profile.name === oldName)) {
        state.activeName = "Padrão";
      }
      updateSelect($("#active-prompt"), state.activeName);
      updateSelect($("#config-prompt"), state.activeName);
      updateSelect($("#playground-prompt"), $("#playground-prompt").value || state.activeName);
      renderSummary();
    }

    function switchView(viewId) {
      document.querySelectorAll(".view").forEach((view) => {
        view.hidden = view.id !== viewId;
      });
      document.querySelectorAll("nav button").forEach((button) => {
        button.classList.toggle("active", button.dataset.view === viewId);
      });
      window.scrollTo({ top: 0, behavior: "smooth" });
      showNotice("");
      if (viewId === "challenge-view") loadChallenge(challengeState.current?.date || null);
      if (viewId === "challenge-view" && challengeEditor) challengeEditor.refresh();
    }

    function appendInline(parent, text) {
      const tokenPattern = /(\[[^\]]+\]\(https?:\/\/[^\s)]+\)|\*\*[^*]+\*\*|__[^_]+__|`[^`]+`|\*[^*]+\*|_[^_]+_)/g;
      let lastIndex = 0;

      for (const match of text.matchAll(tokenPattern)) {
        parent.append(document.createTextNode(text.slice(lastIndex, match.index)));
        const token = match[0];
        const link = token.match(/^\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)$/);
        if (link) {
          const anchor = document.createElement("a");
          anchor.href = link[2];
          anchor.target = "_blank";
          anchor.rel = "noopener noreferrer";
          appendInline(anchor, link[1]);
          parent.append(anchor);
        } else if (
          (token.startsWith("**") && token.endsWith("**")) ||
          (token.startsWith("__") && token.endsWith("__"))
        ) {
          const strong = document.createElement("strong");
          strong.textContent = token.slice(2, -2);
          parent.append(strong);
        } else if (token.startsWith("`") && token.endsWith("`")) {
          const code = document.createElement("code");
          code.textContent = token.slice(1, -1);
          parent.append(code);
        } else {
          const emphasis = document.createElement("em");
          emphasis.textContent = token.slice(1, -1);
          parent.append(emphasis);
        }
        lastIndex = match.index + token.length;
      }

      parent.append(document.createTextNode(text.slice(lastIndex)));
    }

    function renderMarkdown(container, markdown) {
      let paragraph = [];
      let list = null;
      let codeLines = [];
      let insideCode = false;
      const lines = String(markdown).replace(/\r\n?/g, "\n").split("\n");

      function tableCells(line) {
        let text = line.trim();
        if (text.startsWith("|")) text = text.slice(1);
        if (text.endsWith("|") && !text.endsWith("\\|")) text = text.slice(0, -1);
        return text.split(/(?<!\\)\|/).map((cell) => cell.trim().replace(/\\\|/g, "|"));
      }

      function flushParagraph() {
        if (!paragraph.length) return;
        const element = document.createElement("p");
        appendInline(element, paragraph.join(" "));
        container.append(element);
        paragraph = [];
      }

      function flushList() {
        list = null;
      }

      for (let index = 0; index < lines.length; index++) {
        const line = lines[index];
        if (line.trim().startsWith("```")) {
          flushParagraph();
          flushList();
          if (insideCode) {
            const pre = document.createElement("pre");
            const code = document.createElement("code");
            code.textContent = codeLines.join("\n");
            pre.append(code);
            container.append(pre);
            codeLines = [];
          }
          insideCode = !insideCode;
          continue;
        }

        if (insideCode) {
          codeLines.push(line);
          continue;
        }

        if (!line.trim()) {
          flushParagraph();
          flushList();
          continue;
        }

        const separator = lines[index + 1];
        if (line.includes("|") && separator && separator.includes("|")) {
          const headers = tableCells(line);
          const columns = tableCells(separator);
          if (headers.length === columns.length && columns.every((cell) => /^:?-{3,}:?$/.test(cell))) {
            flushParagraph();
            flushList();
            const wrapper = document.createElement("div");
            wrapper.className = "markdown-table";
            const table = document.createElement("table");
            const head = document.createElement("thead");
            const headerRow = document.createElement("tr");
            headers.forEach((header) => {
              const cell = document.createElement("th");
              cell.scope = "col";
              appendInline(cell, header);
              headerRow.append(cell);
            });
            head.append(headerRow);
            table.append(head);
            const body = document.createElement("tbody");
            index++;
            while (index + 1 < lines.length && lines[index + 1].trim() && lines[index + 1].includes("|")) {
              const cells = tableCells(lines[++index]);
              const row = document.createElement("tr");
              headers.forEach((_, column) => {
                const cell = document.createElement("td");
                appendInline(cell, cells[column] || "");
                row.append(cell);
              });
              body.append(row);
            }
            table.append(body);
            wrapper.append(table);
            container.append(wrapper);
            continue;
          }
        }

        const heading = line.match(/^(#{1,3})\s+(.+)$/);
        if (heading) {
          flushParagraph();
          flushList();
          const element = document.createElement(`h${heading[1].length}`);
          appendInline(element, heading[2]);
          container.append(element);
          continue;
        }

        const bullet = line.match(/^\s*[-*+]\s+(.+)$/);
        const ordered = line.match(/^\s*\d+[.)]\s+(.+)$/);
        if (bullet || ordered) {
          flushParagraph();
          const listType = bullet ? "ul" : "ol";
          if (!list || list.tagName.toLowerCase() !== listType) {
            flushList();
            list = document.createElement(listType);
            container.append(list);
          }
          const item = document.createElement("li");
          appendInline(item, (bullet || ordered)[1]);
          list.append(item);
          continue;
        }

        const quote = line.match(/^>\s?(.*)$/);
        if (quote) {
          flushParagraph();
          flushList();
          const blockquote = document.createElement("blockquote");
          appendInline(blockquote, quote[1]);
          container.append(blockquote);
          continue;
        }

        flushList();
        paragraph.push(line.trim());
      }

      flushParagraph();
      if (insideCode) {
        const pre = document.createElement("pre");
        const code = document.createElement("code");
        code.textContent = codeLines.join("\n");
        pre.append(code);
        container.append(pre);
      }
    }

    function appendMessage(role, content) {
      $("#welcome-message")?.remove();
      const message = document.createElement("article");
      message.className = `message ${role}`;
      const label = document.createElement("strong");
      label.textContent = role === "user" ? "Você" : "Tutor";
      const text = document.createElement("div");
      text.className = "content";
      if (role === "assistant") {
        renderMarkdown(text, content);
      } else {
        text.textContent = content;
      }
      message.append(label, text);
      $("#messages").append(message);
      $("#messages").scrollTop = $("#messages").scrollHeight;
    }

    function profilePayload() {
      return {
        name: $("#prompt-name").value.trim(),
        description: $("#prompt-description").value.trim(),
        instructions: $("#prompt-instructions").value.trim(),
        model: "DeepSeek",
        model_version: $("#model-version").value,
        temperature: Number($("#temperature").value),
        thinking_enabled: $("#thinking-enabled").checked,
        reference_count: Number($("#reference-count").value),
        max_tokens: Number($("#max-tokens").value),
      };
    }

    function openPromptForm(profile, isEditing) {
      state.editingName = isEditing ? profile.name : null;
      $("#form-title").textContent = isEditing ? "Editar prompt" : "Adicionar novo prompt";
      $("#prompt-name").value = isEditing ? profile.name : "";
      $("#prompt-description").value = profile.description || "";
      $("#prompt-instructions").value = profile.instructions || "";
      $("#model-version").value = profile.model_version;
      $("#temperature").value = profile.temperature;
      $("#temperature-value").textContent = Number(profile.temperature).toFixed(1);
      $("#thinking-enabled").checked = profile.thinking_enabled;
      $("#temperature").disabled = profile.thinking_enabled;
      $("#reference-count").value = profile.reference_count;
      $("#max-tokens").value = profile.max_tokens;
      $("#prompt-form").hidden = false;
      $("#prompt-name").focus();
    }

    function renderProgress(progress) {
      $("#challenge-level").textContent = `Nível ${progress.level} · ${progress.xp} XP total`;
      $("#challenge-progress").max = progress.next_level_xp;
      $("#challenge-progress").value = progress.level_xp;
      $("#challenge-xp").textContent = `${progress.level_xp} / ${progress.next_level_xp} XP para o próximo nível`;
    }

    function renderChallengeFeedback(correct, feedback, example = "") {
      const result = $("#challenge-feedback");
      result.replaceChildren();
      result.classList.toggle("incorrect", !correct);
      const heading = document.createElement("h3");
      heading.textContent = correct ? "Atividade concluída" : "Continue praticando";
      result.append(heading);
      renderMarkdown(result, feedback);
      if (example) {
        const label = document.createElement("h3");
        label.textContent = "Exemplo de solução";
        result.append(label);
        renderMarkdown(result, example);
      }
      result.hidden = false;
    }

    function readDrafts() {
      try {
        for (let index = 0; index < localStorage.length; index++) {
          const key = localStorage.key(index);
          if (!key || !key.startsWith(draftPrefix)) continue;
          try {
            const draft = JSON.parse(localStorage.getItem(key));
            if (draft && draft.challenge && typeof draft.answer === "string" &&
                typeof draft.challenge.id === "string" && typeof draft.challenge.title === "string" &&
                /^\d{4}-\d{2}-\d{2}:(python|javascript|ia)$/.test(draft.challenge.id) &&
                draft.challenge.id === `${draft.challenge.date}:${draft.challenge.subject}` &&
                key === draftPrefix + draft.challenge.id && draft.answer.trim() &&
                !challengeState.drafts[draft.challenge.id]) {
              challengeState.drafts[draft.challenge.id] = draft;
            }
          } catch (error) {
            continue;
          }
        }
      } catch (error) {
        showNotice("Não foi possível acessar os rascunhos salvos neste navegador.", true);
      }
    }

    function saveDraft(challenge, answer) {
      const key = draftPrefix + challenge.id;
      if (answer.trim()) challengeState.drafts[challenge.id] = { challenge, answer };
      else delete challengeState.drafts[challenge.id];
      try {
        if (answer.trim()) localStorage.setItem(key, JSON.stringify(challengeState.drafts[challenge.id]));
        else localStorage.removeItem(key);
      } catch (error) {
        showNotice("Não foi possível salvar o rascunho no navegador; ele será perdido ao sair da página.", true);
      }
    }

    function renderDrafts() {
      readDrafts();
      const container = $("#challenge-drafts");
      container.replaceChildren();
      const drafts = Object.values(challengeState.drafts).sort((first, second) => second.challenge.id.localeCompare(first.challenge.id));
      if (!drafts.length) {
        container.textContent = "Nenhum rascunho salvo neste navegador.";
        return;
      }
      for (const draft of drafts) {
        const row = document.createElement("div");
        row.className = "draft-item";
        const title = document.createElement("strong");
        title.textContent = `${draft.challenge.date.split("-").reverse().join("/")} · ${draft.challenge.subject.toUpperCase()} · ${draft.challenge.title}`;
        const actions = document.createElement("div");
        const resume = document.createElement("button");
        resume.type = "button";
        resume.className = "secondary";
        resume.textContent = "Continuar";
        resume.addEventListener("click", () => {
          $("#challenge-subject").value = draft.challenge.subject;
          selectChallengeTab("daily");
          loadChallenge(draft.challenge.date);
        });
        const remove = document.createElement("button");
        remove.type = "button";
        remove.className = "secondary";
        remove.textContent = "Excluir";
        remove.addEventListener("click", () => {
          if (!window.confirm("Excluir este rascunho?")) return;
          saveDraft(draft.challenge, "");
          renderDrafts();
        });
        actions.append(resume, remove);
        row.append(title, actions);
        container.append(row);
      }
    }

    async function loadChallenge(day = null) {
      if (challengeState.busy) return;
      const version = ++challengeState.loadVersion;
      const subject = $("#challenge-subject").value;
      challengeState.current = null;
      $("#review-challenge").disabled = true;
      setChallengeAnswerDisabled(true);
      $("#challenge-feedback").hidden = true;
      $("#challenge-title").textContent = "Carregando desafio...";
      $("#challenge-description").textContent = "";
      $("#challenge-date").textContent = "";
      try {
        const dayQuery = day ? `&day=${encodeURIComponent(day)}` : "";
        const data = await request(`/api/challenges/daily?subject=${encodeURIComponent(subject)}${dayQuery}`);
        if (version !== challengeState.loadVersion) return;
        challengeState.current = data.challenge;
        $("#challenge-title").textContent = data.challenge.title;
        $("#challenge-description").textContent = data.challenge.description;
        $("#challenge-date").textContent = `${data.challenge.date.split("-").reverse().join("/")} · ${data.challenge.xp} XP`;
        $("#today-challenge").hidden = data.challenge.date === data.today;
        if (challengeEditor) challengeEditor.setOption("mode", subject === "ia" ? null : subject);
        readDrafts();
        const draft = challengeState.drafts[data.challenge.id];
        setChallengeAnswer(draft?.answer || data.completion?.answer || "");
        setChallengeAnswerDisabled(Boolean(data.completion));
        $("#review-challenge").disabled = Boolean(data.completion) || !data.storage_available;
        if (data.completion) renderChallengeFeedback(true, data.completion.feedback);
        if (data.storage_available) {
          renderProgress(data.progress);
          showNotice(data.completion && draft ? "Atividade já concluída; seu rascunho local está disponível para consulta." : "");
        } else {
          $("#challenge-level").textContent = "Progresso indisponível";
          $("#challenge-progress").value = 0;
          $("#challenge-xp").textContent = "Não foi possível consultar o XP.";
          showNotice("MongoDB indisponível. Você pode salvar rascunhos neste navegador, mas a revisão e o progresso estão indisponíveis.", true);
        }
      } catch (error) {
        if (version !== challengeState.loadVersion) return;
        $("#challenge-title").textContent = "Desafio indisponível";
        showNotice(error.message, true);
      }
    }

    async function loadCompletedChallenges() {
      const container = $("#challenge-history");
      container.textContent = "Carregando atividades...";
      try {
        const records = await request("/api/challenges/completed");
        container.replaceChildren();
        if (!records.length) {
          container.textContent = "Nenhuma atividade concluída ainda.";
          return;
        }
        for (const record of records) {
          const item = document.createElement("details");
          const summary = document.createElement("summary");
          const challenge = record.challenge;
          summary.textContent = `${challenge.date.split("-").reverse().join("/")} · ${challenge.subject.toUpperCase()} · ${challenge.title} · ${challenge.xp} XP`;
          const description = document.createElement("p");
          description.textContent = challenge.description;
          const answerTitle = document.createElement("h3");
          answerTitle.textContent = "Resposta";
          const answer = document.createElement("pre");
          answer.textContent = record.answer;
          const feedbackTitle = document.createElement("h3");
          feedbackTitle.textContent = "Feedback";
          const feedback = document.createElement("div");
          renderMarkdown(feedback, record.feedback);
          item.append(summary, description, answerTitle, answer, feedbackTitle, feedback);
          container.append(item);
        }
      } catch (error) {
        container.textContent = "Não foi possível carregar as atividades.";
        showNotice(error.message, true);
      }
    }

    $("#challenge-subject").addEventListener("change", () => loadChallenge());
    $("#refresh-challenge").addEventListener("click", () => loadChallenge(challengeState.current?.date || null));
    $("#today-challenge").addEventListener("click", () => loadChallenge());
    $("#challenge-answer").addEventListener("input", (event) => {
      if (challengeState.current && !restoringChallengeAnswer) saveDraft(challengeState.current, event.target.value);
    });
    function selectChallengeTab(tab) {
      for (const name of ["daily", "drafts", "history"]) {
        const selected = name === tab;
        $(`#challenge-${name}-tab`).classList.toggle("active", selected);
        $(`#challenge-${name}-tab`).setAttribute("aria-selected", String(selected));
        $(`#challenge-${name}`).hidden = !selected;
      }
      if (tab === "history") loadCompletedChallenges();
      if (tab === "drafts") renderDrafts();
      if (tab === "daily" && challengeEditor) challengeEditor.refresh();
    }
    for (const tab of ["daily", "drafts", "history"]) {
      $(`#challenge-${tab}-tab`).addEventListener("click", () => selectChallengeTab(tab));
    }
    $("#challenge-form").addEventListener("submit", async (event) => {
      event.preventDefault();
      const challenge = challengeState.current;
      const answer = $("#challenge-answer").value.trim();
      if (!challenge || !answer) return;
      challengeState.busy = true;
      $("#review-challenge").disabled = true;
      $("#refresh-challenge").disabled = true;
      $("#challenge-subject").disabled = true;
      setChallengeAnswerDisabled(true);
      $("#review-challenge").textContent = "Revisando...";
      try {
        const result = await request("/api/challenges/review", {
          method: "POST",
          body: JSON.stringify({ subject: challenge.subject, challenge_id: challenge.id, answer }),
        });
        renderChallengeFeedback(result.review.correct, result.review.feedback, result.review.example);
        renderProgress(result.progress);
        if (result.review.correct) {
          if (result.awarded) saveDraft(challenge, "");
          if (!result.awarded) {
            challengeState.busy = false;
            await loadChallenge(challenge.date);
          }
        } else {
          $("#review-challenge").disabled = false;
          setChallengeAnswerDisabled(false);
        }
        showNotice("");
      } catch (error) {
        showNotice(error.message, true);
        $("#review-challenge").disabled = false;
        setChallengeAnswerDisabled(false);
      } finally {
        challengeState.busy = false;
        $("#challenge-subject").disabled = false;
        $("#refresh-challenge").disabled = false;
        $("#review-challenge").textContent = "Revisar atividade";
      }
    });

    document.querySelectorAll("nav button").forEach((button) => {
      button.addEventListener("click", () => switchView(button.dataset.view));
    });

    for (const selector of ["#active-prompt", "#config-prompt"]) {
      $(selector).addEventListener("change", (event) => {
        state.activeName = event.target.value;
        updateSelect($("#active-prompt"), state.activeName);
        updateSelect($("#config-prompt"), state.activeName);
        renderSummary();
      });
    }

    $("#refresh-prompts").addEventListener("click", async () => {
      try {
        await refreshPrompts();
        showNotice("Lista de prompts atualizada.");
      } catch (error) {
        showNotice(error.message, true);
      }
    });

    $("#add-prompt").addEventListener("click", () => {
      const defaultProfile = state.prompts.find((profile) => profile.name === "Padrão");
      openPromptForm(defaultProfile, false);
    });

    $("#edit-prompt").addEventListener("click", () => {
      const profile = state.prompts.find((item) => item.name === state.activeName);
      if (profile && profile.name !== "Padrão") openPromptForm(profile, true);
    });

    $("#cancel-prompt").addEventListener("click", () => {
      $("#prompt-form").hidden = true;
      state.editingName = null;
      showNotice("");
    });

    $("#thinking-enabled").addEventListener("change", (event) => {
      $("#temperature").disabled = event.target.checked;
    });
    $("#temperature").addEventListener("input", (event) => {
      $("#temperature-value").textContent = Number(event.target.value).toFixed(1);
    });

    $("#prompt-form").addEventListener("submit", async (event) => {
      event.preventDefault();
      const payload = profilePayload();
      const isEditing = state.editingName !== null;
      const url = isEditing
        ? `/api/prompts?previous_name=${encodeURIComponent(state.editingName)}`
        : "/api/prompts";
      try {
        const saved = await request(url, {
          method: isEditing ? "PUT" : "POST",
          body: JSON.stringify(payload),
        });
        state.activeName = saved.name;
        $("#prompt-form").hidden = true;
        state.editingName = null;
        await refreshPrompts();
        state.activeName = saved.name;
        updateSelect($("#active-prompt"), saved.name);
        updateSelect($("#config-prompt"), saved.name);
        renderSummary();
        showNotice(isEditing ? "Prompt atualizado e ativado." : "Prompt salvo e ativado.");
      } catch (error) {
        showNotice(error.message, true);
      }
    });

    $("#chat-form").addEventListener("submit", async (event) => {
      event.preventDefault();
      const input = $("#chat-message");
      const message = input.value.trim();
      if (!message) return;
      setChatBusy(true);
      input.value = "";
      appendMessage("user", message);
      try {
        const response = await request("/api/chat", {
          method: "POST",
          body: JSON.stringify({
            message,
            prompt_name: state.activeName,
            history: state.history.slice(-12),
          }),
        });
        appendMessage("assistant", response.answer);
        state.history.push({ role: "user", content: message });
        state.history.push({ role: "assistant", content: response.answer });
        try {
          const existing = state.conversationId;
          const saved = await request(existing ? `/api/conversations/${encodeURIComponent(existing)}/exchanges` : "/api/conversations", {
            method: "POST",
            body: JSON.stringify({ message, answer: response.answer, prompt_name: state.activeName }),
          });
          if (!existing) state.conversationId = saved.id;
          await refreshHistory();
          showNotice("");
        } catch (error) {
          showNotice(`A resposta foi recebida, mas o histórico não pôde ser atualizado: ${error.message}`, true);
        }
      } catch (error) {
        showNotice(error.message, true);
      } finally {
        setChatBusy(false);
        input.focus();
      }
    });

    $("#clear-chat").addEventListener("click", () => {
      resetConversation();
      showNotice("");
    });

    $("#conversation-select").addEventListener("change", async (event) => {
      const selectedId = event.target.value;
      if (!selectedId) {
        resetConversation();
        return;
      }
      setChatBusy(true);
      try {
        const conversation = await request(`/api/conversations/${encodeURIComponent(selectedId)}`);
        state.conversationId = selectedId;
        state.history = conversation.messages;
        $("#messages").replaceChildren();
        for (const turn of state.history) appendMessage(turn.role, turn.content);
        if (state.prompts.some((profile) => profile.name === conversation.prompt_name)) {
          state.activeName = conversation.prompt_name;
          updateSelect($("#active-prompt"), state.activeName);
          updateSelect($("#config-prompt"), state.activeName);
          renderSummary();
          showNotice("");
        } else {
          showNotice("O prompt desta conversa não está mais disponível.", true);
        }
      } catch (error) {
        event.target.value = state.conversationId || "";
        showNotice(error.message, true);
      } finally {
        setChatBusy(false);
      }
    });

    $("#delete-conversation").addEventListener("click", async () => {
      if (!state.conversationId || !window.confirm("Excluir esta conversa?")) return;
      setChatBusy(true);
      try {
        await request(`/api/conversations/${encodeURIComponent(state.conversationId)}`, { method: "DELETE" });
        resetConversation();
        await refreshHistory();
        showNotice("Conversa excluída.");
      } catch (error) {
        showNotice(error.message, true);
      } finally {
        setChatBusy(false);
      }
    });

    $("#run-playground").addEventListener("click", async () => {
      const message = $("#playground-message").value.trim();
      if (!message) {
        showNotice("Digite uma mensagem para testar o prompt.", true);
        return;
      }
      const button = $("#run-playground");
      button.disabled = true;
      $("#playground-result").textContent = "";
      $("#playground-metrics").hidden = true;
      try {
        const response = await request("/api/playground", {
          method: "POST",
          body: JSON.stringify({
            message,
            prompt_name: $("#playground-prompt").value,
            history: [],
          }),
        });
        $("#playground-result").replaceChildren();
        renderMarkdown($("#playground-result"), response.answer);
        const metrics = response.metrics;
        const formatTokens = (value) => value == null ? "Indisponível" : value.toLocaleString("pt-BR");
        $("#metric-prompt-tokens").textContent = formatTokens(metrics.prompt_tokens);
        $("#metric-completion-tokens").textContent = formatTokens(metrics.completion_tokens);
        $("#metric-total-tokens").textContent = formatTokens(metrics.total_tokens);
        $("#metric-characters").textContent = metrics.characters.toLocaleString("pt-BR");
        $("#metric-response-time").textContent = `${metrics.response_time.toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 })} s`;
        const cost = metrics.estimated_cost_max_usd;
        $("#metric-cost").textContent = cost == null
          ? "Indisponível"
          : cost > 0 && cost < 0.01
            ? "< US$ 0,01"
            : `US$ ${cost.toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
        $("#playground-metrics").hidden = false;
        showNotice("");
      } catch (error) {
        showNotice(error.message, true);
      } finally {
        button.disabled = false;
      }
    });

    refreshPrompts().catch((error) => showNotice(error.message, true));
    refreshHistory().catch((error) => showNotice(error.message, true));
  </script>
</body>
</html>
"""

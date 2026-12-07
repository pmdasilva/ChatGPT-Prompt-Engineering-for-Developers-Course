HTML_PAGE = r"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Tutor de IA &amp; Machine Learning</title>
  <style>
    :root {
      color-scheme: light;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
      color: #172033;
      background: #f3f6fb;
    }
    * { box-sizing: border-box; }
    body { margin: 0; min-height: 100vh; }
    header {
      background: linear-gradient(120deg, #173b71, #2767b2);
      color: white;
      padding: 28px max(20px, calc((100% - 980px) / 2));
    }
    header h1 { margin: 0 0 6px; font-size: clamp(1.45rem, 3vw, 2rem); }
    header p { margin: 0; color: #dceaff; }
    main { max-width: 980px; margin: 24px auto; padding: 0 18px 40px; }
    nav { display: flex; gap: 8px; border-bottom: 1px solid #d5deeb; margin-bottom: 20px; }
    button, input, select, textarea { font: inherit; }
    button {
      border: 0; border-radius: 8px; padding: 10px 15px; cursor: pointer;
      background: #e7edf6; color: #203047; font-weight: 600;
    }
    button:hover { filter: brightness(.97); }
    button:disabled { opacity: .55; cursor: not-allowed; }
    nav button { border-radius: 8px 8px 0 0; background: transparent; color: #526179; }
    nav button.active { background: white; color: #1759a6; box-shadow: inset 0 -3px #2474c7; }
    button.primary { background: #1768b5; color: white; }
    button.secondary { background: white; border: 1px solid #ccd6e4; }
    .panel, .card {
      background: white; border: 1px solid #e0e7f0; border-radius: 12px;
      box-shadow: 0 5px 20px #1c37600b;
    }
    .panel { padding: clamp(16px, 3vw, 26px); }
    .card { padding: 18px; margin: 12px 0; }
    .view[hidden], [hidden] { display: none !important; }
    h2 { margin: 0 0 16px; font-size: 1.25rem; }
    h3 { margin: 0 0 10px; font-size: 1rem; }
    label { display: block; margin: 12px 0 6px; font-weight: 600; color: #34445c; }
    input, select, textarea {
      width: 100%; padding: 10px 11px; border: 1px solid #cbd6e4;
      border-radius: 7px; background: white; color: #172033;
    }
    textarea { min-height: 150px; resize: vertical; }
    input[type="checkbox"] { width: auto; margin-right: 8px; }
    input[type="range"] { padding: 0; }
    .grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
    .actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 16px; }
    .muted { color: #65748b; font-size: .92rem; }
    #notice { margin: 0 0 14px; padding: 11px 14px; border-radius: 8px; }
    #notice:empty { display: none; }
    #notice.error { color: #8c2525; background: #fff0ef; }
    #notice.success { color: #205a39; background: #eaf8ef; }
    #messages {
      min-height: 280px; max-height: 54vh; overflow-y: auto; padding: 8px 2px;
    }
    .message { max-width: 88%; padding: 12px 14px; border-radius: 12px; margin: 10px 0; }
    .message.user { margin-left: auto; background: #e9f2ff; }
    .message.assistant { margin-right: auto; background: #f1f3f7; }
    .message strong { display: block; font-size: .8rem; color: #53647b; margin-bottom: 5px; }
    .message .content { white-space: pre-wrap; overflow-wrap: anywhere; line-height: 1.5; }
    .chat-form { display: flex; gap: 8px; margin-top: 10px; }
    .chat-form input { flex: 1; }
    .check-row { display: flex; align-items: center; margin: 14px 0; }
    .check-row label { display: inline; margin: 0; }
    .result { min-height: 80px; white-space: pre-wrap; overflow-wrap: anywhere; line-height: 1.5; }
    @media (max-width: 640px) {
      main { margin-top: 14px; }
      nav { gap: 0; }
      nav button { flex: 1; padding: 10px 6px; font-size: .9rem; }
      .grid { grid-template-columns: 1fr; gap: 0; }
      .message { max-width: 96%; }
    }
  </style>
</head>
<body>
  <header>
    <h1>Tutor de IA &amp; Machine Learning</h1>
    <p>Tire dúvidas, configure prompts e teste suas ideias.</p>
  </header>
  <main>
    <div id="notice" role="status" aria-live="polite"></div>
    <nav aria-label="Seções">
      <button class="active" data-view="chat-view">Chat</button>
      <button data-view="config-view">Configuração do prompt</button>
      <button data-view="playground-view">Playground</button>
    </nav>

    <section id="chat-view" class="view panel">
      <div class="grid">
        <div>
          <label for="active-prompt">Prompt ativo</label>
          <select id="active-prompt"></select>
        </div>
        <div class="actions" style="align-items:end">
          <button id="clear-chat" class="secondary" type="button">Limpar conversa</button>
        </div>
      </div>
      <div id="messages" aria-live="polite"></div>
      <form id="chat-form" class="chat-form">
        <input id="chat-message" maxlength="8000" placeholder="Escreva sua pergunta sobre IA..." required>
        <button id="send-chat" class="primary" type="submit">Enviar</button>
      </form>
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
    </section>
  </main>
  <script>
    const $ = (selector) => document.querySelector(selector);
    const state = { prompts: [], activeName: "Padrão", editingName: null, history: [] };
    const notice = $("#notice");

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
      showNotice("");
    }

    function appendMessage(role, content) {
      const message = document.createElement("article");
      message.className = `message ${role}`;
      const label = document.createElement("strong");
      label.textContent = role === "user" ? "Você" : "Tutor";
      const text = document.createElement("div");
      text.className = "content";
      text.textContent = content;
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
      const button = $("#send-chat");
      button.disabled = true;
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
        showNotice("");
      } catch (error) {
        showNotice(error.message, true);
      } finally {
        button.disabled = false;
        input.focus();
      }
    });

    $("#clear-chat").addEventListener("click", () => {
      state.history = [];
      $("#messages").replaceChildren();
      showNotice("");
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
      try {
        const response = await request("/api/playground", {
          method: "POST",
          body: JSON.stringify({
            message,
            prompt_name: $("#playground-prompt").value,
            history: [],
          }),
        });
        $("#playground-result").textContent = response.answer;
        showNotice("");
      } catch (error) {
        showNotice(error.message, true);
      } finally {
        button.disabled = false;
      }
    });

    refreshPrompts().catch((error) => showNotice(error.message, true));
  </script>
</body>
</html>
"""

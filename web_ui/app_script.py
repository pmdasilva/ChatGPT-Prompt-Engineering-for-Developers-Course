SCRIPT = r"""  <script>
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
"""

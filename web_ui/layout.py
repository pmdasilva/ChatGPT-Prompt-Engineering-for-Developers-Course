HEAD = r"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Tutor de IA &amp; Machine Learning</title>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css">
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/python/python.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/javascript/javascript.min.js"></script>
"""

BODY = r"""</head>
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
      <button data-view="study-view"><span class="nav-icon" aria-hidden="true">05</span>Estudos</button>
      <button data-view="trail-view"><span class="nav-icon" aria-hidden="true">06</span>Trilhas</button>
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

    <section id="study-view" class="view panel" hidden>
      <div class="study-heading">
        <h2>Painel de estudos</h2>
        <div class="study-toolbar">
          <button id="study-prev" class="secondary" type="button" title="Mês anterior" aria-label="Mês anterior">&#8249;</button>
          <h3 id="study-month" aria-live="polite"></h3>
          <button id="study-next" class="secondary" type="button" title="Próximo mês" aria-label="Próximo mês">&#8250;</button>
        </div>
      </div>
      <details class="study-assistant" id="study-backup">
        <summary>Backup de estudos</summary>
        <div class="actions">
          <button id="study-export" class="secondary" type="button">Exportar backup</button>
          <input id="study-import-file" type="file" accept=".json,application/json" aria-label="Arquivo de backup para importar">
        </div>
        <p id="study-backup-status" role="status"></p>
        <button id="study-import-confirm" class="primary" type="button" hidden>Confirmar importação</button>
      </details>
      <dl class="study-stats" aria-live="polite">
        <div><dt>Tempo de estudo</dt><dd id="study-total-time">0 min</dd></div>
        <div><dt>Dias estudados</dt><dd id="study-total-days">0</dd></div>
        <div><dt>Conteúdos estudados</dt><dd id="study-total-content">0</dd></div>
      </dl>
      <div class="study-views" role="tablist" aria-label="Visualização dos estudos">
        <button id="study-agenda-tab" type="button" role="tab" aria-selected="true" aria-controls="study-agenda-panel">Agenda</button>
        <button id="study-progress-tab" type="button" role="tab" aria-selected="false" aria-controls="study-progress-panel" tabindex="-1">Progresso</button>
      </div>
      <div id="study-progress-panel" role="tabpanel" aria-labelledby="study-progress-tab" hidden>
      <section class="study-goals" aria-labelledby="study-goals-title">
        <h3 id="study-goals-title">Metas de estudo</h3>
        <div class="study-goal-grid" aria-live="polite">
          <div><strong>Diária</strong><p id="study-goal-day-period" class="muted"></p><p id="study-goal-day-result"></p><progress id="study-goal-day-progress" aria-label="Progresso da meta diária" hidden></progress></div>
          <div><strong>Semanal</strong><p id="study-goal-week-period" class="muted"></p><p id="study-goal-week-result"></p><progress id="study-goal-week-progress" aria-label="Progresso da meta semanal" hidden></progress></div>
          <div><strong>Mensal</strong><p id="study-goal-month-period" class="muted"></p><p id="study-goal-month-result"></p><progress id="study-goal-month-progress" aria-label="Progresso da meta mensal" hidden></progress></div>
        </div>
        <details>
          <summary>Configurar metas</summary>
          <form id="study-goal-form" class="study-goal-form">
            <div><label for="study-goal-day">Diária (h)</label><input id="study-goal-day" type="number" min="0" max="24" step="0.01" placeholder="Sem meta"></div>
            <div><label for="study-goal-week">Semanal (h)</label><input id="study-goal-week" type="number" min="0" max="168" step="0.01" placeholder="Sem meta"></div>
            <div><label for="study-goal-month">Mensal (h)</label><input id="study-goal-month" type="number" min="0" max="744" step="0.01" placeholder="Sem meta"></div>
            <button type="submit" class="secondary">Salvar metas</button>
          </form>
          <p id="study-goal-status" class="muted" role="status"></p>
        </details>
      </section>
      <div class="study-charts">
        <section aria-labelledby="study-week-title">
          <h3 id="study-week-title">Tempo por semana</h3>
          <ul id="study-week-chart" class="study-chart-list" aria-labelledby="study-week-title"></ul>
          <p id="study-week-empty" class="muted">Nenhum estudo neste mês.</p>
        </section>
        <section aria-labelledby="study-content-title">
          <h3 id="study-content-title">Tempo por conteúdo</h3>
          <div class="study-content-layout">
            <div id="study-donut" class="study-donut" aria-hidden="true" hidden><strong id="study-donut-total" class="study-donut-total"></strong></div>
            <ul id="study-content-chart" class="study-chart-list" aria-labelledby="study-content-title"></ul>
          </div>
          <p id="study-content-empty" class="muted">Nenhum estudo registrado neste mês.</p>
          <section id="study-planned-month" class="study-planned" aria-labelledby="study-planned-title" hidden>
            <h4 id="study-planned-title">Planejado nas trilhas</h4>
            <ul id="study-planned-month-list" class="study-chart-list"></ul>
          </section>
        </section>
      </div>
      </div>
      <div id="study-agenda-panel" class="study-layout" role="tabpanel" aria-labelledby="study-agenda-tab">
        <div>
          <div class="study-calendar-heading"><h3>Calendário</h3><button id="study-today" class="secondary" type="button">Hoje</button></div>
          <div class="study-grid muted" aria-hidden="true">
            <span>Seg</span><span>Ter</span><span>Qua</span><span>Qui</span><span>Sex</span><span>Sáb</span><span>Dom</span>
          </div>
          <div id="study-days" class="study-grid" role="group" aria-label="Dias do mês"></div>
          <div class="study-key muted"><span class="studied">Com registro</span><span class="planned">Planejado na trilha</span><span>Sem registro</span></div>
          <section class="study-agenda" aria-labelledby="study-selected">
          <div class="study-day-heading">
            <div><h3 id="study-selected" aria-live="polite"></h3><p id="study-day-summary" class="muted"></p></div>
            <button id="study-add-day" class="secondary" type="button">Adicionar estudo neste dia</button>
          </div>
          <p id="study-empty" class="muted">Nenhum estudo registrado neste dia.</p>
          <ol id="study-entries" class="study-entries trail-timeline" aria-label="Sessões em ordem de horário" hidden></ol>
          <section id="study-planned-day" class="study-planned" aria-labelledby="study-planned-day-title" hidden>
            <h4 id="study-planned-day-title">Planejado para este dia</h4>
            <ul id="study-planned-day-list"></ul>
          </section>
          </section>
        </div>
        <div class="study-tools">
        <section class="pomodoro" aria-labelledby="pomodoro-title">
          <div><h3 id="pomodoro-title">Pomodoro</h3><span id="pomodoro-phase" class="muted" role="status">Foco · 25 min</span></div>
          <span id="pomodoro-clock" class="pomodoro-clock" role="timer" aria-label="Tempo restante">25:00</span>
          <div class="actions">
            <button id="pomodoro-toggle" class="primary" type="button">Iniciar foco</button>
            <button id="pomodoro-reset" class="secondary" type="button" disabled>Reiniciar ciclo</button>
            <button id="pomodoro-preview" class="secondary" type="button">Testar som</button>
          </div>
          <details class="pomodoro-settings">
            <summary>Ajustar Pomodoro</summary>
            <form id="pomodoro-settings">
              <fieldset id="pomodoro-fields" aria-label="Duração das etapas">
                <div><label for="pomodoro-focus">Foco (min)</label><input id="pomodoro-focus" type="number" min="1" max="180" value="25" required></div>
                <div><label for="pomodoro-break">Descanso (min)</label><input id="pomodoro-break" type="number" min="1" max="180" value="5" required></div>
                <button class="secondary" type="submit">Salvar tempos</button>
              </fieldset>
            </form>
          </details>
          <p id="pomodoro-status" class="pomodoro-status" role="status" hidden></p>
          <button id="pomodoro-log" class="secondary" type="button" hidden>Registrar foco concluído</button>
        </section>
        <details class="study-assistant">
          <summary>Assistente de registro</summary>
          <form id="study-assistant-form" class="study-form">
            <div><label for="study-description">Descrição do estudo</label><textarea id="study-description" maxlength="1200" placeholder="Ontem fiz um curso de Python das 19h às 20h30." required></textarea></div>
            <p class="muted">A descrição é enviada à DeepSeek. Não inclua dados sensíveis.</p>
            <div class="actions"><button id="study-suggest" class="secondary" type="submit">Preencher com IA</button></div>
            <p id="study-assistant-status" role="status"></p>
          </form>
        </details>
        <form id="study-form" class="study-form">
          <h3 id="study-form-title">Registrar estudo</h3>
          <div><label for="study-name">Nome do conteúdo</label><input id="study-name" maxlength="120" required></div>
          <div><label for="study-type">Tipo de conteúdo</label><input id="study-type" maxlength="60" list="study-types" required><datalist id="study-types"><option value="Curso"></option><option value="Exercício"></option><option value="Leitura"></option></datalist></div>
          <div><label for="study-trail">Trilha (opcional)</label><select id="study-trail"><option value="">Sem vínculo</option></select></div>
          <div id="study-task-field" hidden><label for="study-task">Conteúdo da trilha (opcional)</label><select id="study-task"><option value="">Sem vínculo com um conteúdo</option></select></div>
          <div><label for="study-start">Início</label><input id="study-start" type="datetime-local" required></div>
          <div><label for="study-end">Fim</label><input id="study-end" type="datetime-local" required></div>
          <div id="study-focus-time" hidden><p id="study-focus-summary" class="muted"></p><button id="study-focus-manual" class="secondary" type="button">Usar intervalo manual</button></div>
          <div class="actions"><button id="study-save" class="primary" type="submit">Salvar estudo</button><button id="study-cancel" class="secondary" type="button" hidden>Cancelar edição</button></div>
          <p id="study-status" class="muted" role="status">Registros salvos neste navegador.</p>
        </form>
        </div>
      </div>
    </section>

    <section id="trail-view" class="view panel" hidden>
      <div class="trail-heading"><h2>Trilhas de estudo</h2><button id="trail-new" class="primary" type="button">Nova trilha</button></div>
      <p id="trail-status" class="muted" role="status"></p>
      <div class="trail-layout">
        <aside aria-label="Lista de trilhas">
          <section class="trail-group" aria-labelledby="trail-timeline-title">
            <h3 id="trail-timeline-title" class="study-calendar-title" tabindex="-1">Em andamento</h3>
            <p id="trail-empty" class="muted">Nenhuma trilha em andamento.</p>
            <ol id="trail-timeline" class="trail-list"></ol>
          </section>
          <section class="trail-group" aria-labelledby="trail-finished-title">
            <h3 id="trail-finished-title" class="study-calendar-title" tabindex="-1">Finalizadas</h3>
            <p id="trail-finished-empty" class="muted">Nenhuma trilha finalizada.</p>
            <ol id="trail-finished" class="trail-list"></ol>
          </section>
        </aside>
        <div class="trail-workspace">
          <p id="trail-workspace-empty" class="muted">Nenhuma trilha selecionada.</p>
          <section id="trail-detail" class="trail-detail" aria-labelledby="trail-detail-title" hidden>
            <div class="trail-heading"><h3 id="trail-detail-title" tabindex="-1"></h3><span id="trail-detail-state" class="trail-period"></span></div>
            <p id="trail-detail-period" class="trail-meta muted"></p>
            <p id="trail-detail-summary" class="trail-meta"></p>
            <progress id="trail-detail-progress" class="trail-progress" aria-label="Conteúdos concluídos" hidden></progress>
            <div id="trail-detail-actions" class="actions trail-actions"></div>
            <div class="trail-section">
            <h4 class="study-calendar-title">Linha do tempo dos conteúdos</h4>
            <p id="trail-task-empty" class="muted">Nenhum conteúdo nesta trilha.</p>
            <ol id="trail-tasks" class="trail-timeline" aria-label="Linha do tempo dos conteúdos"></ol>
            <details id="trail-task-editor" class="trail-task-editor">
            <summary>Adicionar conteúdo</summary>
            <form id="trail-task-form" class="study-form">
              <h4 id="trail-task-title">Adicionar conteúdo</h4>
              <div><label for="trail-task-name">Nome do conteúdo</label><input id="trail-task-name" maxlength="120" required></div>
              <div><label for="trail-task-date">Data planejada</label><input id="trail-task-date" type="date" min="0001-01-01" max="9999-12-31" required></div>
              <div class="actions"><button id="trail-task-save" class="primary" type="submit">Salvar conteúdo</button><button id="trail-task-cancel" class="secondary" type="button" hidden>Cancelar edição</button></div>
            </form>
            </details>
            <p id="trail-task-status" class="muted" role="status"></p>
            </div>
          </section>
        <form id="trail-form" class="study-form" hidden>
          <h3 id="trail-form-title">Planejar trilha</h3>
          <div><label for="trail-name">Nome da trilha</label><input id="trail-name" maxlength="120" required></div>
          <div><label for="trail-start">Data de início</label><input id="trail-start" type="date" min="0001-01-01" max="9999-12-31" required></div>
          <div><label for="trail-days">Dias planejados</label><input id="trail-days" type="number" min="1" max="3650" required></div>
          <div><label for="trail-hours">Horas planejadas (opcional)</label><input id="trail-hours" type="number" min="0" max="87600" step="0.25"></div>
          <div class="actions"><button id="trail-save" class="primary" type="submit">Salvar trilha</button><button id="trail-cancel" class="secondary" type="button">Cancelar</button></div>
        </form>
        </div>
      </div>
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
"""

FOOTER = r"""</body>
</html>
"""

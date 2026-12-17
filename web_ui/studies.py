SCRIPT = r"""  <script>
    const studyStorage = {
      sessionsKey: "study-sessions-v1",
      trailKey: "study-trail-v1",
      goalsKey: "study-goals-v1",
      pomodoroKey: "study-pomodoro-v1",
      trailId: (trail, index) => typeof trail.id === "string" && trail.id ? trail.id : `legacy-${index}`,
      taskId: (task, index) => typeof task.id === "string" && task.id ? task.id : `legacy-task-${index}`,
      validSegments(segments) {
        return Array.isArray(segments) && segments.length > 0 && segments.every((segment, index) => segment
          && Number.isSafeInteger(segment.start) && Number.isSafeInteger(segment.end) && segment.start < segment.end
          && (index === 0 || segments[index - 1].end <= segment.start));
      },
      intervals(entry) {
        return this.validSegments(entry.segments) ? entry.segments : [entry];
      },
      elapsed(entry, start = -Infinity, end = Infinity) {
        return this.intervals(entry).reduce((total, segment) => total + Math.max(0, Math.min(end, segment.end) - Math.max(start, segment.start)), 0);
      },
      overlaps(first, second) {
        return this.intervals(first).some((segment) => this.elapsed(second, segment.start, segment.end) > 0);
      },
      duration(milliseconds) {
        const minutes = Math.round(milliseconds / 60000);
        const hours = Math.floor(minutes / 60);
        return hours ? `${hours} h ${minutes % 60} min` : `${minutes} min`;
      },
    };
    (() => {
      const byId = (id) => document.getElementById(`study-${id}`);
      const { sessionsKey: storageKey, trailKey, goalsKey, trailId, taskId, duration } = studyStorage;
      const goalLimits = { day: 1440, week: 10080, month: 44640 };
      const goals = { day: 0, week: 0, month: 0 };
      const today = new Date();
      const monthFormat = new Intl.DateTimeFormat("pt-BR", { month: "long", year: "numeric" });
      const dateFormat = new Intl.DateTimeFormat("pt-BR", { dateStyle: "long" });
      const shortDate = new Intl.DateTimeFormat("pt-BR", { day: "2-digit", month: "2-digit" });
      const timeFormat = new Intl.DateTimeFormat("pt-BR", { hour: "2-digit", minute: "2-digit", hourCycle: "h23" });
      const topicColors = ["#247962", "#ad6417", "#386bb1", "#a84f68", "#74763b", "#665aab", "#00808c", "#85633f"];
      let selected = today.getDate();
      let month = new Date(today.getFullYear(), today.getMonth(), 1);
      let sessions = [];
      let plansByDate = new Map();
      let trailNames = new Map();
      let trailTasks = new Map();
      let storageAvailable = true;
      let editing = null;
      let focusDraft = null;

      try {
        const saved = JSON.parse(localStorage.getItem(storageKey) ?? "[]");
        if (!Array.isArray(saved)) throw new TypeError();
        sessions = saved.filter((entry) => entry && typeof entry.name === "string" && typeof entry.type === "string"
          && Number.isFinite(entry.start) && Number.isFinite(entry.end) && entry.end > entry.start);
      } catch {
        storageAvailable = false;
        byId("status").textContent = "Não foi possível carregar os estudos deste navegador.";
      }

      try {
        const saved = JSON.parse(localStorage.getItem(goalsKey));
        for (const [period, limit] of Object.entries(goalLimits)) {
          const value = saved?.[period];
          if (Number.isInteger(value) && value >= 0 && value <= limit) goals[period] = value;
          byId(`goal-${period}`).value = goals[period] ? Number((goals[period] / 60).toFixed(2)) : "";
        }
      } catch {
        byId("goal-status").textContent = "Não foi possível carregar as metas deste navegador.";
      }

      function dayDate(day) {
        const date = new Date(month);
        date.setDate(day);
        return date;
      }

      function studyForRange(startDate, endDate) {
        const start = startDate.getTime();
        const end = endDate.getTime();
        return sessions.filter((entry) => entry.start < end && entry.end > start)
          .map((entry) => ({ entry, elapsed: studyStorage.elapsed(entry, start, end) }))
          .filter((study) => study.elapsed > 0);
      }

      function studyForDay(day) {
        return studyForRange(dayDate(day), dayDate(day + 1));
      }

      function showGoals() {
        const date = dayDate(selected);
        const weekStart = selected - (date.getDay() + 6) % 7;
        const nextMonth = new Date(month);
        nextMonth.setMonth(month.getMonth() + 1);
        const periods = {
          day: [date, dayDate(selected + 1), shortDate.format(date)],
          week: [dayDate(weekStart), dayDate(weekStart + 7), `${shortDate.format(dayDate(weekStart))} a ${shortDate.format(dayDate(weekStart + 6))}`],
          month: [month, nextMonth, monthFormat.format(month)],
        };
        for (const [period, [start, end, label]] of Object.entries(periods)) {
          const elapsed = studyForRange(start, end).reduce((total, study) => total + study.elapsed, 0);
          const target = goals[period] * 60000;
          byId(`goal-${period}-period`).textContent = label;
          const result = target ? `${duration(elapsed)} / ${duration(target)}${elapsed >= target ? " · Atingida" : ""}` : `${duration(elapsed)} · Sem meta`;
          byId(`goal-${period}-result`).textContent = result;
          const progress = byId(`goal-${period}-progress`);
          progress.hidden = !target;
          if (target) {
            progress.max = target;
            progress.value = Math.min(elapsed, target);
            progress.setAttribute("aria-valuetext", result);
          }
        }
      }

      function persist(updated, failureMessage) {
        try {
          if (!storageAvailable) throw new Error();
          localStorage.setItem(storageKey, JSON.stringify(updated));
        } catch {
          byId("status").textContent = failureMessage;
          return false;
        }
        sessions = updated;
        document.dispatchEvent(new Event("study-sessions-changed"));
        return true;
      }

      function inputDate(timestamp) {
        const date = new Date(timestamp);
        return new Date(timestamp - date.getTimezoneOffset() * 60000).toISOString().slice(0, 16);
      }

      function readPlans() {
        const plans = new Map();
        trailNames = new Map();
        trailTasks = new Map();
        function add(date, name, trail, detail, id, task) {
          if (typeof date !== "string" || typeof name !== "string" || !name.trim()) return;
          if (!plans.has(date)) plans.set(date, []);
          plans.get(date).push({ name, trail, detail, id, task });
        }
        try {
          const trails = JSON.parse(localStorage.getItem(trailKey) ?? "[]");
          for (const [index, trail] of (Array.isArray(trails) ? trails : []).entries()) {
            if (typeof trail?.name !== "string") continue;
            const id = trailId(trail, index);
            trailNames.set(id, trail.name);
            const tasks = new Map();
            trailTasks.set(id, tasks);
            add(trail.start, trail.name, null, "Início da trilha", id);
            for (const [taskIndex, task] of (Array.isArray(trail.tasks) ? trail.tasks : []).entries()) {
              if (typeof task?.name !== "string") continue;
              const contentId = taskId(task, taskIndex);
              tasks.set(contentId, task.name);
              add(task.date, task.name, trail.name, task.done === true ? "Conteúdo concluído" : "Conteúdo planejado", id, contentId);
            }
          }
        } catch {
          return new Map();
        }
        return plans;
      }

      function plansForDay(day) {
        return plansByDate.get(inputDate(dayDate(day).getTime()).slice(0, 10)) ?? [];
      }

      function populateSelect(select, choices, selectedId) {
        select.replaceChildren(...choices.map(([id, name]) => {
          const option = document.createElement("option");
          option.value = id;
          option.textContent = name;
          return option;
        }));
        select.value = selectedId || "";
      }

      function showTaskOptions(selectedId) {
        const trail = byId("trail").value;
        const tasks = trailTasks.get(trail) ?? new Map();
        const choices = [["", "Sem vínculo com um conteúdo"], ...tasks];
        if (selectedId && !tasks.has(selectedId)) choices.push([selectedId, "Conteúdo indisponível"]);
        byId("task-field").hidden = !trail || (tasks.size === 0 && !selectedId);
        populateSelect(byId("task"), choices, trail ? selectedId : null);
      }

      function showTrailOptions(selectedId, selectedTask) {
        const choices = [["", "Sem vínculo"], ...trailNames];
        if (selectedId && !trailNames.has(selectedId)) choices.push([selectedId, "Trilha indisponível"]);
        populateSelect(byId("trail"), choices, selectedId);
        showTaskOptions(selectedTask);
      }

      function prepareStudy(day, name, id, task) {
        if (editing) return;
        const start = dayDate(day);
        start.setHours(9);
        if (name) byId("name").value = name;
        if (id) showTrailOptions(id, task);
        if (!focusDraft) {
          byId("start").value = inputDate(start.getTime());
          byId("end").value = "";
        }
        byId("name").focus();
      }

      function setFocusDraft(draft) {
        focusDraft = draft;
        byId("focus-time").hidden = !draft;
        byId("start").readOnly = !!draft;
        byId("end").readOnly = !!draft;
        if (draft) {
          const { segments } = draft;
          byId("start").value = inputDate(segments[0].start);
          byId("end").value = inputDate(segments.at(-1).end);
          byId("focus-summary").textContent = `${duration(studyStorage.elapsed(draft))} de foco efetivo, sem contar pausas.`;
        }
      }

      const studyViews = ["agenda", "progress"];

      function selectStudyView(view) {
        for (const name of studyViews) {
          const active = name === view;
          const tab = byId(`${name}-tab`);
          tab.setAttribute("aria-selected", active);
          tab.tabIndex = active ? 0 : -1;
          byId(`${name}-panel`).hidden = !active;
        }
      }

      function showPlans(period, rows, buttons) {
        byId(`planned-${period}`).hidden = rows.length === 0;
        byId(`planned-${period}-list`).replaceChildren(...rows.map(({ plan, day }) => {
          const item = document.createElement("li");
          const label = document.createElement("div");
          const name = document.createElement("strong");
          name.textContent = plan.name;
          const detail = document.createElement("small");
          detail.className = "muted";
          detail.textContent = [period === "month" ? shortDate.format(dayDate(day)) : null, plan.trail, plan.detail].filter(Boolean).join(" · ");
          label.append(name, detail);
          item.append(label);
          if (period === "month" || plan.trail) {
            const button = document.createElement("button");
            button.type = "button";
            button.className = "secondary";
            button.textContent = period === "month" ? "Ver dia" : "Registrar estudo";
            button.setAttribute("aria-label", `${button.textContent}: ${plan.name}`);
            button.disabled = period === "day" && !!editing;
            button.addEventListener("click", () => {
              if (period === "month") {
                selectStudyView("agenda");
                buttons[day - 1].click();
                buttons[day - 1].focus();
              } else {
                prepareStudy(day, plan.name, plan.id, plan.task);
              }
            });
            item.append(button);
          }
          return item;
        }));
      }

      function setEditing(entry) {
        editing = entry;
        byId("add-day").disabled = !!entry;
        byId("planned-day-list").querySelectorAll("button").forEach((button) => { button.disabled = !!entry; });
        byId("form").reset();
        setFocusDraft(null);
        showTrailOptions(entry?.trailId, entry?.taskId);
        byId("form-title").textContent = entry ? "Editar estudo" : "Registrar estudo";
        byId("save").textContent = entry ? "Salvar alterações" : "Salvar estudo";
        byId("cancel").hidden = !entry;
        if (entry) {
          delete byId("status").dataset.celebrate;
          byId("name").value = entry.name;
          byId("type").value = entry.type;
          byId("start").value = inputDate(entry.start);
          byId("end").value = inputDate(entry.end);
          if (studyStorage.validSegments(entry.segments)) setFocusDraft({ segments: entry.segments });
          byId("status").textContent = "";
          byId("name").focus();
        }
      }

      function removeEntry(entry) {
        if (!window.confirm(`Excluir o registro de estudo de "${entry.name}"?`)) return;
        delete byId("status").dataset.celebrate;
        if (!persist(sessions.filter((session) => session !== entry), "Não foi possível excluir o estudo.")) return;
        if (editing === entry) setEditing(null);
        byId("status").textContent = "Estudo excluído.";
        render();
        byId("days").querySelector('[aria-pressed="true"]').focus();
      }

      function showDay(buttons) {
        buttons.forEach((button, index) => button.setAttribute("aria-pressed", index + 1 === selected));
        showGoals();
        const studies = studyForDay(selected).sort((first, second) => first.entry.start - second.entry.start);
        byId("selected").textContent = dateFormat.format(dayDate(selected));
        const total = studies.reduce((sum, study) => sum + study.elapsed, 0);
        byId("day-summary").textContent = `${studies.length} ${studies.length === 1 ? "sessão" : "sessões"} · ${duration(total)}`;
        showPlans("day", plansForDay(selected).map((plan) => ({ plan, day: selected })), buttons);
        byId("empty").hidden = studies.length > 0;
        const list = byId("entries");
        list.hidden = studies.length === 0;
        list.replaceChildren(...studies.map(({ entry, elapsed }) => {
          const item = document.createElement("li");
          const period = document.createElement("span");
          period.className = "trail-period";
          const dayStart = dayDate(selected).getTime();
          const dayEnd = dayDate(selected + 1).getTime();
          const intervals = studyStorage.intervals(entry).filter((interval) => interval.start < dayEnd && interval.end > dayStart);
          const last = intervals.at(-1);
          period.textContent = `${timeFormat.format(Math.max(intervals[0].start, dayStart))} – ${last.end >= dayEnd ? "24:00" : timeFormat.format(last.end)}`;
          const title = document.createElement("strong");
          title.textContent = entry.name;
          const detail = document.createElement("div");
          detail.className = "muted";
          const trailName = trailNames.get(entry.trailId);
          detail.textContent = [entry.type, `${duration(elapsed)}${entry.segments ? " de foco" : ""}`, trailName].filter(Boolean).join(" · ");
          const actions = document.createElement("div");
          actions.className = "actions";
          for (const [label, action] of [["Editar", setEditing], ["Excluir", removeEntry]]) {
            const button = document.createElement("button");
            button.type = "button";
            button.className = "secondary";
            button.textContent = label;
            button.setAttribute("aria-label", `${label}: ${entry.name}`);
            button.addEventListener("click", () => action(entry));
            actions.append(button);
          }
          item.append(period, title, detail, actions);
          return item;
        }));
      }

      function contentKey(name) {
        return name.normalize("NFD").replace(/\p{M}/gu, "").trim().replace(/\s+/g, " ").toLocaleLowerCase("pt-BR");
      }

      function showWeeks(rows) {
        const chart = byId("week-chart");
        const max = rows.reduce((largest, row) => Math.max(largest, row.elapsed), 0);
        byId("week-empty").hidden = max > 0;
        chart.replaceChildren(...(max ? rows : []).map(({ label, elapsed }) => {
          const item = document.createElement("li");
          const line = document.createElement("div");
          line.className = "study-chart-line";
          const name = document.createElement("span");
          name.textContent = label;
          const time = document.createElement("span");
          time.textContent = duration(elapsed);
          line.append(name, time);
          const track = document.createElement("div");
          track.className = "study-chart-track";
          track.setAttribute("aria-hidden", "true");
          const bar = document.createElement("div");
          bar.className = "study-chart-bar";
          bar.style.width = `${100 * elapsed / max}%`;
          track.append(bar);
          item.append(line, track);
          return item;
        }));
      }

      function showContents(rows, total) {
        const donut = byId("donut");
        donut.hidden = !total;
        byId("content-empty").hidden = !!total;
        byId("donut-total").textContent = duration(total);
        const stops = [];
        let accumulated = 0;
        const legend = rows.map(({ label, elapsed }, index) => {
          const color = topicColors[index] ?? `hsl(${(index * 137.508) % 360} 45% 45%)`;
          const from = 100 * accumulated / total;
          accumulated += elapsed;
          stops.push(`${color} ${from}% ${100 * accumulated / total}%`);
          const item = document.createElement("li");
          item.className = "study-chart-line";
          const name = document.createElement("span");
          name.className = "study-content-label";
          const swatch = document.createElement("span");
          swatch.className = "study-content-swatch";
          swatch.style.backgroundColor = color;
          name.append(swatch, document.createTextNode(label));
          const time = document.createElement("span");
          time.textContent = duration(elapsed);
          item.append(name, time);
          return item;
        });
        donut.style.background = stops.length ? `conic-gradient(${stops.join(", ")})` : "";
        byId("content-chart").replaceChildren(...legend);
      }

      function render() {
        plansByDate = readPlans();
        showTrailOptions(byId("trail").value, byId("task").value);
        const calendar = byId("days");
        calendar.replaceChildren();
        byId("month").textContent = monthFormat.format(month);
        const offset = (month.getDay() + 6) % 7;
        for (let blank = 0; blank < offset; blank++) calendar.append(document.createElement("span"));
        const lastDate = new Date(month);
        lastDate.setMonth(month.getMonth() + 1, 0);
        const buttons = [];
        const weeks = [];
        const contents = new Map();
        const monthlyPlans = [];
        let studiedDays = 0;
        let totalTime = 0;
        for (let day = 1; day <= lastDate.getDate(); day++) {
          const studies = studyForDay(day);
          const elapsed = studies.reduce((sum, study) => sum + study.elapsed, 0);
          const weekIndex = Math.floor((day - 1 + offset) / 7);
          weeks[weekIndex] ??= { start: day, elapsed: 0 };
          weeks[weekIndex].end = day;
          weeks[weekIndex].elapsed += elapsed;
          for (const study of studies) {
            const key = contentKey(study.entry.name);
            if (!contents.has(key)) contents.set(key, { label: study.entry.name.trim().replace(/\s+/g, " "), elapsed: 0 });
            contents.get(key).elapsed += study.elapsed;
          }
          const button = document.createElement("button");
          button.type = "button";
          button.className = "study-day";
          const number = document.createElement("span");
          number.className = "study-day-number";
          number.textContent = day;
          const time = document.createElement("span");
          time.className = "study-day-time";
          time.textContent = elapsed ? duration(elapsed) : "";
          const compact = document.createElement("span");
          compact.className = "study-day-compact";
          if (elapsed) {
            const minutes = Math.round(elapsed / 60000);
            const hours = Math.floor(minutes / 60);
            compact.textContent = hours ? `${hours}h${minutes % 60 ? String(minutes % 60).padStart(2, "0") : ""}` : `${minutes}m`;
          }
          button.append(number, time, compact);
          const planned = plansForDay(day);
          if (planned.length) {
            button.dataset.planned = "";
            for (const plan of planned) monthlyPlans.push({ plan, day });
          }
          if (elapsed) {
            button.dataset.studied = "";
            studiedDays++;
            totalTime += elapsed;
          }
          if (dayDate(day).toDateString() === today.toDateString()) button.setAttribute("aria-current", "date");
          button.setAttribute("aria-label", `${dateFormat.format(dayDate(day))}: ${elapsed ? duration(elapsed) : "sem registro"}${planned.length ? `, ${planned.length} ${planned.length === 1 ? "item planejado" : "itens planejados"}` : ""}`);
          button.addEventListener("click", () => {
            selected = day;
            showDay(buttons);
          });
          buttons.push(button);
        }
        calendar.append(...buttons);
        byId("total-days").textContent = studiedDays;
        byId("total-time").textContent = duration(totalTime);
        byId("total-content").textContent = contents.size;
        showWeeks(weeks.map(({ start, end, elapsed }) => ({ label: start === end ? `Dia ${start}` : `Dias ${start} a ${end}`, elapsed })));
        showContents([...contents.values()].sort((first, second) => second.elapsed - first.elapsed), totalTime);
        showPlans("month", monthlyPlans, buttons);
        showDay(buttons);
      }

      function moveMonth(step) {
        month.setMonth(month.getMonth() + step);
        selected = month.getMonth() === today.getMonth() && month.getFullYear() === today.getFullYear() ? today.getDate() : 1;
        render();
      }

      byId("prev").addEventListener("click", () => moveMonth(-1));
      byId("next").addEventListener("click", () => moveMonth(1));
      byId("today").addEventListener("click", () => {
        month = new Date(today.getFullYear(), today.getMonth(), 1);
        selected = today.getDate();
        render();
      });
      studyViews.forEach((view, index) => {
        const tab = byId(`${view}-tab`);
        tab.addEventListener("click", () => selectStudyView(view));
        tab.addEventListener("keydown", (event) => {
          const target = { Home: 0, End: studyViews.length - 1, ArrowLeft: (index + studyViews.length - 1) % studyViews.length, ArrowRight: (index + 1) % studyViews.length }[event.key];
          if (typeof target !== "number") return;
          event.preventDefault();
          selectStudyView(studyViews[target]);
          byId(`${studyViews[target]}-tab`).focus();
        });
      });
      byId("add-day").addEventListener("click", () => prepareStudy(selected));
      byId("trail").addEventListener("change", () => showTaskOptions(null));
      byId("focus-manual").addEventListener("click", () => {
        setFocusDraft(null);
        byId("start").focus();
      });
      document.addEventListener("study-pomodoro-draft", (event) => {
        if (editing) {
          byId("status").textContent = "Conclua ou cancele a edição antes de registrar o foco do Pomodoro.";
          return;
        }
        const draft = event.detail;
        setFocusDraft(draft);
        const date = new Date(draft.segments[0].start);
        month = new Date(date.getFullYear(), date.getMonth(), 1);
        selected = date.getDate();
        selectStudyView("agenda");
        render();
        byId("status").textContent = "Foco preenchido. Escolha o conteúdo e salve o estudo.";
        byId("name").focus();
      });
      document.addEventListener("study-trails-changed", render);
      window.addEventListener("storage", (event) => {
        if (event.key === trailKey || event.key === null) render();
      });
      byId("goal-form").addEventListener("submit", (event) => {
        event.preventDefault();
        const updated = {};
        for (const [period, limit] of Object.entries(goalLimits)) {
          const hours = Number(byId(`goal-${period}`).value);
          if (!Number.isFinite(hours) || hours < 0 || hours > limit / 60) return;
          updated[period] = Math.round(hours * 60);
        }
        try {
          localStorage.setItem(goalsKey, JSON.stringify(updated));
        } catch {
          byId("goal-status").textContent = "Não foi possível salvar as metas.";
          return;
        }
        Object.assign(goals, updated);
        showGoals();
        byId("goal-status").textContent = "Metas salvas neste navegador.";
      });
      byId("cancel").addEventListener("click", () => {
        setEditing(null);
        byId("status").textContent = "Edição cancelada.";
        byId("name").focus();
      });
      byId("assistant-form").addEventListener("submit", async (event) => {
        event.preventDefault();
        const description = byId("description").value.trim();
        const button = byId("suggest");
        const status = byId("assistant-status");
        if (button.disabled) return;
        if (!description) {
          status.textContent = "Descreva a sessão de estudo.";
          return;
        }
        const fields = ["name", "type", "start", "end", "trail", "task"];
        const before = fields.map((field) => byId(field).value);
        const currentEntry = editing;
        const currentFocus = focusDraft;
        const selectedDate = inputDate(dayDate(selected).getTime()).slice(0, 10);
        button.disabled = true;
        status.textContent = "Interpretando a descrição…";
        try {
          const draft = await request("/api/studies/draft", {
            method: "POST",
            body: JSON.stringify({ description, today: inputDate(Date.now()).slice(0, 10), selected_date: selectedDate }),
          });
          if (currentEntry !== editing || currentFocus !== focusDraft || selectedDate !== inputDate(dayDate(selected).getTime()).slice(0, 10)
            || description !== byId("description").value.trim() || fields.some((field, index) => byId(field).value !== before[index])) {
            status.textContent = "Você alterou os dados enquanto a sugestão era gerada. Envie a descrição novamente para aplicá-la.";
            return;
          }
          const suggested = fields.slice(0, focusDraft ? 2 : 4).filter((field) => typeof draft[field] === "string" && draft[field]);
          for (const field of suggested) byId(field).value = draft[field];
          status.textContent = !suggested.length ? "Não encontrei uma sessão clara. Inclua o conteúdo, a data e os horários."
            : suggested.length < 4 ? "Preenchimento parcial. Confira os dados e complete o que falta antes de salvar."
            : "Sugestão preenchida. Confira os dados antes de salvar o estudo.";
        } catch (error) {
          status.textContent = error.message || "Não foi possível gerar a sugestão. O formulário manual continua disponível.";
        } finally {
          button.disabled = false;
        }
      });
      byId("form").addEventListener("submit", (event) => {
        event.preventDefault();
        const name = byId("name").value.trim();
        const type = byId("type").value.trim();
        const startValue = byId("start").value;
        const endValue = byId("end").value;
        const start = focusDraft ? new Date(focusDraft.segments[0].start)
          : editing && startValue === inputDate(editing.start) ? new Date(editing.start) : new Date(startValue);
        const end = focusDraft ? new Date(focusDraft.segments.at(-1).end)
          : editing && endValue === inputDate(editing.end) ? new Date(editing.end) : new Date(endValue);
        const status = byId("status");
        delete status.dataset.celebrate;
        if (!name || !type) {
          status.textContent = "Preencha o nome e o tipo de conteúdo.";
          return;
        }
        if (!(end > start)) {
          status.textContent = "O fim deve ser posterior ao início.";
          return;
        }
        const record = { name, type, start: start.getTime(), end: end.getTime(), trailId: byId("trail").value || null, taskId: byId("task").value || null };
        if (focusDraft) record.segments = focusDraft.segments;
        if (sessions.some((entry) => entry !== editing && studyStorage.overlaps(entry, record))) {
          status.textContent = "Já existe um registro nesse intervalo de horário.";
          return;
        }
        const updated = editing ? sessions.map((entry) => entry === editing ? record : entry) : [...sessions, record];
        if (!persist(updated, "Não foi possível salvar. Verifique o armazenamento do navegador.")) return;
        month = new Date(start);
        month.setDate(1);
        month.setHours(0, 0, 0, 0);
        selected = start.getDate();
        if (editing) {
          status.textContent = "Estudo atualizado.";
        } else {
          status.textContent = `Boa! Você registrou mais ${duration(studyStorage.elapsed(record))} de estudo.`;
          status.dataset.celebrate = "";
          if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
            status.animate([{ opacity: 0.3, transform: "translateY(6px)" }, { opacity: 1, transform: "translateY(0)" }], { duration: 260, easing: "ease-out" });
          }
        }
        if (focusDraft?.id) document.dispatchEvent(new CustomEvent("study-pomodoro-saved", { detail: focusDraft.id }));
        setEditing(null);
        render();
      });
      render();
    })();
  </script>
"""

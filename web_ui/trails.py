SCRIPT = r"""  <script>
    (() => {
      const byId = (id) => document.getElementById(`trail-${id}`);
      const { sessionsKey, trailKey: storageKey, trailId, taskId, duration } = studyStorage;
      const dateFormat = new Intl.DateTimeFormat("pt-BR", { dateStyle: "medium", timeZone: "UTC" });
      const dateKey = (date) => date.toISOString().slice(0, 10);
      const today = new Date();
      const localToday = dateKey(new Date(today.getTime() - today.getTimezoneOffset() * 60000));
      const latestDate = Date.parse("9999-12-31");
      let courses = [];
      let editing = null;
      let active = null;
      let taskEditing = null;
      let dedicatedTime = new Map();
      let taskTime = new Map();
      let storageAvailable = true;
      const hoursFormat = new Intl.NumberFormat("pt-BR", { maximumFractionDigits: 2 });

      function endDate(start, days) {
        const date = new Date(start);
        date.setUTCDate(date.getUTCDate() + days - 1);
        return date;
      }

      function validName(name) {
        return typeof name === "string" && !!name.trim() && name.length <= 120;
      }

      function validDate(value) {
        return typeof value === "string" && /^\d{4}-\d{2}-\d{2}$/.test(value) && value >= "0001-01-01"
          && Number.isFinite(Date.parse(value)) && dateKey(new Date(value)) === value;
      }

      function validHours(hours) {
        return Number.isInteger(hours * 4) && typeof hours === "number" && hours >= 0 && hours <= 87600;
      }

      function validTask(task) {
        return task && validName(task.name) && validDate(task.date);
      }

      function validCourse(course) {
        return course && validName(course.name) && validDate(course.start)
          && Number.isInteger(course.days) && course.days >= 1 && course.days <= 3650
          && endDate(course.start, course.days).getTime() <= latestDate;
      }

      try {
        const saved = JSON.parse(localStorage.getItem(storageKey) ?? "[]");
        if (!Array.isArray(saved)) throw new TypeError();
        courses = saved.map((course, index) => validCourse(course) ? ({
          ...course,
          id: trailId(course, index),
          hours: validHours(course.hours) ? course.hours : null,
          finished: course.finished === true,
          tasks: Array.isArray(course.tasks) ? course.tasks.map((task, taskIndex) => validTask(task) ? { ...task, id: taskId(task, taskIndex) } : null).filter(Boolean) : [],
        }) : null).filter(Boolean);
      } catch {
        storageAvailable = false;
        byId("status").textContent = "Não foi possível carregar a trilha deste navegador.";
      }

      function persist(updated, statusId = "status") {
        try {
          if (!storageAvailable) throw new Error();
          localStorage.setItem(storageKey, JSON.stringify(updated));
        } catch {
          byId(statusId).textContent = "Não foi possível salvar a trilha.";
          return false;
        }
        courses = updated;
        document.dispatchEvent(new Event("study-trails-changed"));
        return true;
      }

      function setEditing(course) {
        editing = course;
        byId("form-title").textContent = course ? "Editar trilha" : "Planejar trilha";
        byId("save").textContent = course ? "Salvar alterações" : "Salvar trilha";
        byId("name").value = course?.name ?? "";
        byId("start").value = course?.start ?? localToday;
        byId("days").value = course?.days ?? "";
        byId("hours").value = course?.hours ?? "";
      }

      function openForm(course) {
        setEditing(course);
        byId("form").hidden = false;
        byId("status").textContent = "";
        render();
        byId("name").focus();
      }

      function removeCourse(course) {
        if (!window.confirm(`Excluir a trilha "${course.name}" e todos os seus conteúdos?`)) return;
        if (!persist(courses.filter((entry) => entry !== course))) return;
        if (editing === course) setEditing(null);
        if (active === course) {
          active = courses.find((entry) => !entry.finished) ?? courses[0] ?? null;
          setTaskEditing(null);
          byId("task-editor").open = false;
          byId("task-status").textContent = "";
        }
        byId("status").textContent = "Trilha excluída.";
        render();
        byId(course.finished ? "finished-title" : "timeline-title").focus();
      }

      function replaceCourse(previous, course, statusId) {
        if (!persist(courses.map((entry) => entry === previous ? course : entry), statusId)) return false;
        if (editing === previous) editing = course;
        if (active === previous) active = course;
        return true;
      }

      function actionButton(label, name, action) {
        const button = document.createElement("button");
        button.type = "button";
        button.className = "secondary";
        button.textContent = label;
        button.setAttribute("aria-label", `${label}: ${name}`);
        button.addEventListener("click", action);
        return button;
      }

      function toggleCourse(course) {
        if (!replaceCourse(course, { ...course, finished: !course.finished })) return;
        byId("status").textContent = course.finished ? "Trilha reaberta." : "Trilha finalizada.";
        render();
        byId(course.finished ? "timeline-title" : "finished-title").focus();
      }

      function setTaskEditing(task) {
        taskEditing = task;
        byId("task-title").textContent = task ? "Editar conteúdo" : "Adicionar conteúdo";
        byId("task-save").textContent = task ? "Salvar alterações" : "Salvar conteúdo";
        byId("task-cancel").hidden = !task;
        byId("task-name").value = task?.name ?? "";
        byId("task-date").value = task?.date ?? active?.start ?? localToday;
        if (task) {
          byId("task-editor").open = true;
          byId("task-status").textContent = "";
          byId("task-name").focus();
        }
      }

      function showCourse(course) {
        active = course;
        byId("form").hidden = true;
        byId("task-editor").open = false;
        setTaskEditing(null);
        byId("task-status").textContent = "";
        render();
        byId("detail-title").focus();
      }

      function saveTasks(tasks, message) {
        if (!replaceCourse(active, { ...active, tasks }, "task-status")) return false;
        byId("task-status").textContent = message;
        render();
        return true;
      }

      function renderDetail() {
        byId("detail").hidden = !active || !byId("form").hidden;
        byId("workspace-empty").hidden = !!active || !byId("form").hidden;
        if (byId("detail").hidden) return;
        byId("detail-title").textContent = active.name;
        byId("detail-state").textContent = active.finished ? "Finalizada" : "Em andamento";
        byId("detail-period").textContent = plannedPeriod(active);
        const completed = active.tasks.filter((task) => task.done === true).length;
        const hours = active.hours === null ? "" : ` · ${hoursFormat.format(active.hours)} h planejadas`;
        byId("detail-summary").textContent = `${completed}/${active.tasks.length} conteúdos concluídos · ${timeStudied(active)}${hours}`;
        const progress = byId("detail-progress");
        progress.hidden = active.tasks.length === 0;
        if (active.tasks.length) {
          progress.max = active.tasks.length;
          progress.value = completed;
        }
        const course = active;
        byId("detail-actions").replaceChildren(
          actionButton("Editar trilha", course.name, () => openForm(course)),
          actionButton(course.finished ? "Reabrir" : "Finalizar", course.name, () => toggleCourse(course)),
          actionButton("Excluir trilha", course.name, () => removeCourse(course)),
        );
        byId("task-empty").hidden = active.tasks.length > 0;
        const ordered = [...active.tasks].sort((first, second) => first.date.localeCompare(second.date));
        byId("tasks").replaceChildren(...ordered.map((task, index) => {
          const item = document.createElement("li");
          const period = document.createElement("p");
          period.className = "trail-period";
          period.textContent = dateFormat.format(new Date(task.date));
          const label = document.createElement("label");
          label.className = "trail-task-label";
          const checkbox = document.createElement("input");
          checkbox.type = "checkbox";
          checkbox.checked = task.done === true;
          checkbox.setAttribute("aria-label", `Conteúdo concluído: ${task.name}`);
          checkbox.addEventListener("change", () => {
            const changed = { ...task, done: checkbox.checked };
            if (saveTasks(active.tasks.map((entry) => entry === task ? changed : entry), checkbox.checked ? "Conteúdo concluído." : "Conteúdo reaberto.")) {
              if (taskEditing === task) taskEditing = changed;
              byId("tasks").children[index].querySelector("input").focus();
            } else {
              checkbox.checked = task.done === true;
            }
          });
          const name = document.createElement("span");
          name.textContent = task.name;
          label.append(checkbox, name);
          const time = document.createElement("small");
          time.className = "muted";
          time.textContent = `${duration(taskTime.get(active.id)?.get(task.id) ?? 0)} de estudo registrado`;
          const actions = document.createElement("div");
          actions.className = "actions";
          actions.append(actionButton("Editar", task.name, () => setTaskEditing(task)), actionButton("Excluir", task.name, () => {
            if (!window.confirm(`Excluir o conteúdo "${task.name}"?`)) return;
            if (!saveTasks(active.tasks.filter((entry) => entry !== task), "Conteúdo excluído.")) return;
            if (taskEditing === task) setTaskEditing(null);
            byId("detail-title").focus();
          }));
          item.append(period, label, time, actions);
          return item;
        }));
      }

      function plannedPeriod(course) {
        const first = new Date(course.start);
        const dates = course.days === 1 ? dateFormat.format(first) : dateFormat.formatRange(first, endDate(course.start, course.days));
        return `${dates} · ${course.days} ${course.days === 1 ? "dia planejado" : "dias planejados"}`;
      }

      function timeStudied(course) {
        return `${duration(dedicatedTime.get(course.id) ?? 0)} de estudo registrado`;
      }

      function readDedicatedTime() {
        const totals = new Map();
        const tasks = new Map();
        try {
          const saved = JSON.parse(localStorage.getItem(sessionsKey) ?? "[]");
          for (const entry of Array.isArray(saved) ? saved : []) {
            if (!entry || typeof entry.trailId !== "string" || !Number.isFinite(entry.start) || !Number.isFinite(entry.end) || entry.end <= entry.start) continue;
            const elapsed = studyStorage.elapsed(entry);
            totals.set(entry.trailId, (totals.get(entry.trailId) ?? 0) + elapsed);
            if (typeof entry.taskId === "string") {
              if (!tasks.has(entry.trailId)) tasks.set(entry.trailId, new Map());
              const subtotals = tasks.get(entry.trailId);
              subtotals.set(entry.taskId, (subtotals.get(entry.taskId) ?? 0) + elapsed);
            }
          }
        } catch {
          return { dedicatedTime: new Map(), taskTime: new Map() };
        }
        return { dedicatedTime: totals, taskTime: tasks };
      }

      function render() {
        ({ dedicatedTime, taskTime } = readDedicatedTime());
        const sorted = [...courses].sort((first, second) => first.start.localeCompare(second.start));
        const current = [];
        const finished = [];
        for (const course of sorted) {
          const item = document.createElement("li");
          const button = document.createElement("button");
          button.type = "button";
          button.setAttribute("aria-pressed", course === active && byId("form").hidden);
          button.setAttribute("aria-controls", "trail-detail");
          button.addEventListener("click", () => showCourse(course));
          const title = document.createElement("strong");
          title.textContent = course.name;
          const status = document.createElement("small");
          status.className = "muted";
          const completed = course.tasks.filter((task) => task.done === true).length;
          status.textContent = `${completed}/${course.tasks.length} conteúdos concluídos`;
          if (course.finished) status.textContent += ` · ${timeStudied(course)}`;
          button.append(title, status);
          item.append(button);
          (course.finished ? finished : current).push(item);
        }
        byId("empty").hidden = current.length > 0;
        byId("finished-empty").hidden = finished.length > 0;
        byId("timeline").replaceChildren(...current);
        byId("finished").replaceChildren(...finished);
        renderDetail();
      }

      byId("new").addEventListener("click", () => openForm(null));
      byId("cancel").addEventListener("click", () => {
        setEditing(null);
        byId("form").hidden = true;
        byId("status").textContent = "Edição cancelada.";
        render();
        byId(active ? "detail-title" : "new").focus();
      });
      byId("form").addEventListener("submit", (event) => {
        event.preventDefault();
        const hours = byId("hours").value === "" ? null : byId("hours").valueAsNumber;
        const course = { id: editing?.id ?? crypto.randomUUID(), name: byId("name").value.trim(), start: byId("start").value, days: byId("days").valueAsNumber, hours, tasks: editing?.tasks ?? [], finished: editing?.finished ?? false };
        if (!validCourse(course) || (hours !== null && !validHours(hours))) {
          byId("status").textContent = "Informe um nome, uma data de início e uma duração válida.";
          return;
        }
        const isEditing = !!editing;
        if (!(isEditing ? replaceCourse(editing, course) : persist([...courses, course]))) return;
        byId("status").textContent = isEditing ? "Trilha atualizada." : "Trilha criada.";
        setEditing(null);
        showCourse(course);
      });
      byId("task-cancel").addEventListener("click", () => {
        setTaskEditing(null);
        byId("task-status").textContent = "Edição cancelada.";
        byId("task-name").focus();
      });
      byId("task-form").addEventListener("submit", (event) => {
        event.preventDefault();
        if (!active) return;
        const task = { id: taskEditing?.id ?? crypto.randomUUID(), name: byId("task-name").value.trim(), date: byId("task-date").value, done: taskEditing?.done ?? false };
        if (!validTask(task)) {
          byId("task-status").textContent = "Informe um nome e uma data válidos.";
          return;
        }
        const tasks = taskEditing ? active.tasks.map((entry) => entry === taskEditing ? task : entry) : [...active.tasks, task];
        if (saveTasks(tasks, taskEditing ? "Conteúdo atualizado." : "Conteúdo adicionado à trilha.")) {
          setTaskEditing(null);
          byId("task-name").focus();
        }
      });
      document.addEventListener("study-sessions-changed", render);
      window.addEventListener("storage", (event) => {
        if (event.key === sessionsKey || event.key === null) render();
      });
      setEditing(null);
      active = courses.find((course) => !course.finished) ?? courses[0] ?? null;
      setTaskEditing(null);
      render();
    })();
  </script>
"""

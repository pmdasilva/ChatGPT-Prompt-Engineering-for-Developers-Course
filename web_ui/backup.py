SCRIPT = r"""  <script>
    (() => {
      const { sessionsKey, trailKey, goalsKey, pomodoroKey, trailId, taskId } = studyStorage;
      const byId = (id) => document.getElementById(`study-${id}`);
      const file = byId("import-file");
      const confirm = byId("import-confirm");
      const status = byId("backup-status");
      const noticeKey = "study-backup-notice";
      let candidate = null;
      let preview = null;

      function ensure(condition) {
        if (!condition) throw new Error("Arquivo de backup inválido.");
      }

      const text = (value, limit) => typeof value === "string" && !!value.trim() && value.length <= limit;
      const optionalId = (value) => value == null || text(value, 120);
      const number = (value, min, max) => Number.isInteger(value) && value >= min && value <= max;
      const date = (value) => typeof value === "string" && /^\d{4}-\d{2}-\d{2}$/.test(value) && value >= "0001-01-01"
        && Number.isFinite(Date.parse(value)) && new Date(value).toISOString().slice(0, 10) === value;

      function validate(data) {
        ensure(data?.version === 1 && Array.isArray(data.sessions) && Array.isArray(data.trails));
        const sessions = data.sessions.map((entry) => {
          ensure(entry && text(entry.name, 120) && text(entry.type, 60)
            && number(entry.start, -62135596800000, 253402300799999) && number(entry.end, -62135596800000, 253402300799999)
            && entry.start < entry.end && optionalId(entry.trailId) && optionalId(entry.taskId));
          const result = { name: entry.name, type: entry.type, start: entry.start, end: entry.end, trailId: entry.trailId ?? null, taskId: entry.taskId ?? null };
          if (entry.segments != null) {
            ensure(studyStorage.validSegments(entry.segments) && entry.segments[0].start === entry.start && entry.segments.at(-1).end === entry.end);
            result.segments = entry.segments.map(({ start, end }) => ({ start, end }));
          }
          return result;
        });
        const ids = new Set();
        const trails = data.trails.map((trail, index) => {
          ensure(trail && text(trail.name, 120) && date(trail.start) && number(trail.days, 1, 3650)
            && Date.parse(trail.start) + (trail.days - 1) * 86400000 <= Date.parse("9999-12-31")
            && optionalId(trail.id) && (trail.tasks == null || Array.isArray(trail.tasks))
            && (trail.hours == null || (typeof trail.hours === "number" && number(trail.hours * 4, 0, 350400))));
          const id = trailId(trail, index);
          ensure(!ids.has(id));
          ids.add(id);
          const tasks = (trail.tasks ?? []).map((task, index) => {
            ensure(task && text(task.name, 120) && date(task.date) && optionalId(task.id));
            return { id: taskId(task, index), name: task.name, date: task.date, done: task.done === true };
          });
          const taskIds = tasks.filter((task) => task.id).map((task) => task.id);
          ensure(taskIds.length === new Set(taskIds).size);
          return { id, name: trail.name, start: trail.start, days: trail.days, hours: trail.hours ?? null, tasks, finished: trail.finished === true };
        });
        const goals = data.goals ?? null;
        ensure(goals === null || (number(goals.day, 0, 1440) && number(goals.week, 0, 10080) && number(goals.month, 0, 44640)));
        const pomodoro = data.pomodoro ?? null;
        ensure(pomodoro === null || (number(pomodoro.focus, 1, 180) && number(pomodoro.break, 1, 180)));
        return { version: 1, sessions, trails,
          goals: goals && { day: goals.day, week: goals.week, month: goals.month },
          pomodoro: pomodoro && { focus: pomodoro.focus, break: pomodoro.break } };
      }

      function snapshot() {
        const raw = new Map([sessionsKey, trailKey, goalsKey, pomodoroKey].map((key) => [key, localStorage.getItem(key)]));
        const read = (key) => JSON.parse(raw.get(key));
        return { raw, data: validate({ version: 1, sessions: read(sessionsKey) ?? [], trails: read(trailKey) ?? [],
          goals: read(goalsKey), pomodoro: read(pomodoroKey)?.minutes }) };
      }

      function planImport(incoming) {
        const { raw, data } = snapshot();
        const writes = new Map();
        const trails = new Map(data.trails.map((trail) => [trail.id, trail]));
        const conflictingTrails = new Set();
        let duplicates = 0;
        let conflicts = 0;
        for (const trail of incoming.trails) {
          const existing = trails.get(trail.id);
          if (!existing) trails.set(trail.id, trail);
          else if (JSON.stringify(existing) === JSON.stringify(trail)) duplicates++;
          else { conflictingTrails.add(trail.id); conflicts++; }
        }
        const sessions = [...data.sessions];
        const knownSessions = new Set(sessions.map((entry) => JSON.stringify(entry)));
        for (const entry of incoming.sessions) {
          const key = JSON.stringify(entry);
          if (conflictingTrails.has(entry.trailId)) conflicts++;
          else if (knownSessions.has(key)) duplicates++;
          else if (sessions.some((saved) => studyStorage.overlaps(saved, entry))) conflicts++;
          else { sessions.push(entry); knownSessions.add(key); }
        }
        const newSessions = sessions.length - data.sessions.length;
        const newTrails = trails.size - data.trails.length;
        if (newSessions) writes.set(sessionsKey, JSON.stringify(sessions));
        if (newTrails) writes.set(trailKey, JSON.stringify([...trails.values()]));
        const newGoals = incoming.goals && raw.get(goalsKey) === null;
        const newPomodoro = incoming.pomodoro && raw.get(pomodoroKey) === null;
        if (newGoals) writes.set(goalsKey, JSON.stringify(incoming.goals));
        if (newPomodoro) writes.set(pomodoroKey, JSON.stringify({ minutes: incoming.pomodoro }));
        const summary = `${newSessions} sessões e ${newTrails} trilhas novas. ${duplicates} itens já existentes e ${conflicts} conflitos ignorados. Metas: ${newGoals ? "importar" : "sem alteração"}. Pomodoro: ${newPomodoro ? "importar preferências" : "sem alteração"}.`;
        return { raw, writes, summary };
      }

      try {
        const notice = sessionStorage.getItem(noticeKey);
        if (notice) {
          switchView("study-view");
          byId("backup").open = true;
          status.textContent = notice;
          sessionStorage.removeItem(noticeKey);
        }
      } catch {
        status.textContent = "";
      }

      byId("export").addEventListener("click", () => {
        try {
          const { data } = snapshot();
          const url = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }));
          const link = document.createElement("a");
          link.href = url;
          link.download = `backup-estudos-${new Date().toISOString().slice(0, 10)}.json`;
          link.click();
          setTimeout(() => URL.revokeObjectURL(url), 1000);
        } catch {
          status.textContent = "Não foi possível exportar os dados de estudo.";
        }
      });

      file.addEventListener("change", async () => {
        const selected = file.files[0];
        candidate = null;
        preview = null;
        confirm.hidden = true;
        if (!selected) return;
        try {
          ensure(selected.size <= 10 * 1024 * 1024);
          const incoming = validate(JSON.parse(await selected.text()));
          if (file.files[0] !== selected) return;
          preview = planImport(incoming);
          candidate = incoming;
          status.textContent = preview.summary;
          confirm.hidden = preview.writes.size === 0;
        } catch {
          if (file.files[0] === selected) status.textContent = "Não foi possível ler o backup ou os dados locais. Nenhum dado foi alterado.";
        }
      });

      confirm.addEventListener("click", () => {
        if (!candidate || !preview) return;
        const written = [];
        let current;
        try {
          current = planImport(candidate);
          if ([...current.raw].some(([key, value]) => value !== preview.raw.get(key))) {
            preview = current;
            status.textContent = `Os dados locais mudaram. Confira a nova prévia: ${preview.summary}`;
            confirm.hidden = preview.writes.size === 0;
            return;
          }
          for (const [key, data] of current.writes) {
            localStorage.setItem(key, data);
            written.push(key);
          }
        } catch {
          try {
            for (const key of written.reverse()) {
              if (current.raw.get(key) === null) localStorage.removeItem(key);
              else localStorage.setItem(key, current.raw.get(key));
            }
            status.textContent = "Não foi possível importar. Os dados locais foram preservados.";
          } catch {
            status.textContent = "A importação foi interrompida e nem todos os dados puderam ser restaurados. Mantenha o arquivo de backup.";
          }
          return;
        }
        try {
          sessionStorage.setItem(noticeKey, `Importação concluída. ${current.summary}`);
        } finally {
          window.location.reload();
        }
      });
    })();
  </script>
"""

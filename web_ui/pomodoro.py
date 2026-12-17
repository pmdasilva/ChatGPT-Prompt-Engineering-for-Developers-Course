SCRIPT = r"""  <script>
    (() => {
      const storageKey = studyStorage.pomodoroKey;
      const minutes = { focus: 25, break: 5 };
      const clock = document.getElementById("pomodoro-clock");
      const phaseLabel = document.getElementById("pomodoro-phase");
      const toggle = document.getElementById("pomodoro-toggle");
      const log = document.getElementById("pomodoro-log");
      const reset = document.getElementById("pomodoro-reset");
      const inputs = { focus: document.getElementById("pomodoro-focus"), break: document.getElementById("pomodoro-break") };
      const fields = document.getElementById("pomodoro-fields");
      const status = document.getElementById("pomodoro-status");
      const validMinutes = (value) => Number.isInteger(value) && value >= 1 && value <= 180;
      const fullTime = (phase) => minutes[phase] * 60000;
      const initialState = () => ({ phase: "focus", remaining: fullTime("focus"), deadline: null, segments: [], segmentStart: null });
      let state = initialState();
      let completed = null;
      let interval;
      let audio;

      try {
        const saved = JSON.parse(localStorage.getItem(storageKey));
        if (validMinutes(saved?.minutes?.focus) && validMinutes(saved?.minutes?.break)) {
          Object.assign(minutes, saved.minutes);
          state = initialState();
        }
        if (saved && (saved.phase === "focus" || saved.phase === "break")
          && Number.isFinite(saved.remaining) && saved.remaining > 0 && saved.remaining <= fullTime(saved.phase)
          && (saved.deadline === null || Number.isSafeInteger(saved.deadline))) {
          const segmentStart = Number.isSafeInteger(saved.segmentStart) ? saved.segmentStart : saved.deadline === null ? null : saved.deadline - saved.remaining;
          state = { ...saved, segments: studyStorage.validSegments(saved.segments) ? saved.segments : [], segmentStart };
        }
        if (typeof saved?.completed?.id === "string" && studyStorage.validSegments(saved.completed.segments)) completed = saved.completed;
      } catch {
        state = initialState();
      }
      inputs.focus.value = minutes.focus;
      inputs.break.value = minutes.break;

      function persist() {
        try {
          localStorage.setItem(storageKey, JSON.stringify({ ...state, minutes, completed }));
          return true;
        } catch {
          return false;
        }
      }

      function endSegment(end) {
        if (state.phase === "focus" && Number.isSafeInteger(state.segmentStart) && end > state.segmentStart) {
          state.segments.push({ start: state.segmentStart, end });
        }
        state.segmentStart = null;
      }

      function announce(message) {
        status.hidden = !message;
        status.textContent = message;
      }

      async function enableSound() {
        try {
          const AudioContext = window.AudioContext || window.webkitAudioContext;
          if (!AudioContext) return false;
          audio ??= new AudioContext();
          if (audio.state !== "running") await audio.resume();
          return audio.state === "running";
        } catch {
          return false;
        }
      }

      function playSound() {
        if (audio?.state !== "running") return;
        [523.25, 659.25, 783.99].forEach((frequency, index) => {
          const start = audio.currentTime + index * 0.13;
          const oscillator = audio.createOscillator();
          const volume = audio.createGain();
          oscillator.frequency.value = frequency;
          volume.gain.setValueAtTime(0.001, start);
          volume.gain.exponentialRampToValueAtTime(0.14, start + 0.025);
          volume.gain.exponentialRampToValueAtTime(0.001, start + 0.3);
          oscillator.connect(volume);
          volume.connect(audio.destination);
          oscillator.onended = () => { oscillator.disconnect(); volume.disconnect(); };
          oscillator.start(start);
          oscillator.stop(start + 0.31);
        });
      }

      function update() {
        let remaining = state.deadline === null ? state.remaining : state.deadline - Date.now();
        if (remaining <= 0) {
          const phase = state.phase === "focus" ? "break" : "focus";
          endSegment(state.deadline);
          if (phase === "break" && studyStorage.validSegments(state.segments)
            && studyStorage.elapsed(state) === fullTime("focus")) {
            completed = { id: crypto.randomUUID(), segments: state.segments };
          }
          remaining = fullTime(phase);
          state = { ...initialState(), phase, remaining };
          clearInterval(interval);
          persist();
          playSound();
          announce(phase === "break" ? "Foco concluído. Hora de descansar!" : "Descanso concluído. Pronto para mais um ciclo?");
        }
        const seconds = Math.ceil(remaining / 1000);
        clock.textContent = `${String(Math.floor(seconds / 60)).padStart(2, "0")}:${String(seconds % 60).padStart(2, "0")}`;
        const phaseText = `${state.phase === "focus" ? "Foco" : "Pausa"} · ${minutes[state.phase]} min`;
        if (phaseLabel.textContent !== phaseText) phaseLabel.textContent = phaseText;
        const running = state.deadline !== null;
        const paused = state.remaining < fullTime(state.phase);
        const action = running ? "Pausar" : paused ? "Retomar" : state.phase === "focus" ? "Iniciar foco" : "Iniciar pausa";
        if (toggle.textContent !== action) toggle.textContent = action;
        reset.disabled = !running && !paused && state.phase === "focus";
        fields.disabled = running || paused;
        log.hidden = !completed;
      }

      toggle.addEventListener("click", () => {
        const running = state.deadline !== null;
        update();
        if (running && state.deadline === null) return;
        if (running) {
          const now = Math.min(Date.now(), state.deadline - 1);
          state.remaining = state.deadline - now;
          endSegment(now);
          state.deadline = null;
          clearInterval(interval);
        } else {
          void enableSound();
          announce("");
          const now = Date.now();
          state.deadline = now + state.remaining;
          if (state.phase === "focus") state.segmentStart = now;
          interval = setInterval(update, 250);
        }
        persist();
        update();
      });

      reset.addEventListener("click", () => {
        clearInterval(interval);
        state = initialState();
        announce("");
        persist();
        update();
        toggle.focus();
      });

      document.getElementById("pomodoro-settings").addEventListener("submit", (event) => {
        event.preventDefault();
        if (fields.disabled || !validMinutes(inputs.focus.valueAsNumber) || !validMinutes(inputs.break.valueAsNumber)) return;
        minutes.focus = inputs.focus.valueAsNumber;
        minutes.break = inputs.break.valueAsNumber;
        state.remaining = fullTime(state.phase);
        announce(persist() ? "Tempos salvos." : "Tempos alterados apenas nesta página.");
        update();
      });

      document.getElementById("pomodoro-preview").addEventListener("click", async () => {
        if (await enableSound()) playSound();
        else announce("O som está indisponível neste navegador.");
      });

      log.addEventListener("click", () => {
        if (completed) document.dispatchEvent(new CustomEvent("study-pomodoro-draft", { detail: completed }));
      });
      document.addEventListener("study-pomodoro-saved", (event) => {
        if (completed?.id !== event.detail) return;
        completed = null;
        persist();
        update();
      });

      document.addEventListener("click", (event) => {
        if (event.isTrusted && state.deadline !== null && !audio) void enableSound();
      });
      document.addEventListener("visibilitychange", update);
      update();
      if (state.deadline !== null) interval = setInterval(update, 250);
    })();
  </script>
"""

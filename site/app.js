(() => {
  "use strict";

  // Theme management
  const THEME_STORE = "agi-ladder-theme";
  const themeToggle = document.querySelector("#theme-toggle");
  const systemTheme = window.matchMedia("(prefers-color-scheme: light)");

  function getSavedTheme() {
    try {
      const saved = localStorage.getItem(THEME_STORE);
      return saved === "light" || saved === "dark" ? saved : null;
    } catch {
      return null;
    }
  }

  let savedTheme = getSavedTheme();
  let hasUserPreference = savedTheme !== null;

  function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;

    if (themeToggle) {
      const nextTheme = theme === "dark" ? "light" : "dark";

      themeToggle.textContent = nextTheme === "light" ? "☀ Light" : "☾ Dark";
      themeToggle.setAttribute("aria-label", `Switch to ${nextTheme} theme`);
      themeToggle.title = `Switch to ${nextTheme} theme`;
    }
  }

  // Use saved preference, or follow the operating system
  applyTheme(savedTheme || (systemTheme.matches ? "light" : "dark"));

  // Handle manual theme switching
  themeToggle?.addEventListener("click", () => {
    const currentTheme = document.documentElement.dataset.theme;
    const nextTheme = currentTheme === "dark" ? "light" : "dark";

    applyTheme(nextTheme);
    hasUserPreference = true;

    try {
      localStorage.setItem(THEME_STORE, nextTheme);
    } catch {
      // Theme still works for this session if storage is unavailable.
    }
  });

  // Follow system changes only when the user has no saved preference
  systemTheme.addEventListener("change", (event) => {
    if (!hasUserPreference) {
      applyTheme(event.matches ? "light" : "dark");
    }
  });

  const D = window.LADDER;
  if (!D) {
    document.body.insertAdjacentHTML("afterbegin", "<p style='padding:1rem'>Run <code>python scripts/build.py</code> to create data.js.</p>");
    return;
  }
  const COLORS = { 1: "var(--l1)", 2: "var(--l2)", 3: "var(--l3)", 4: "var(--l4)", 5: "var(--l5)" };
  const INKS = { 1: "var(--ink1)", 2: "var(--ink2)", 3: "var(--ink3)", 4: "var(--ink4)", 5: "var(--ink5)" };
  const color = n => COLORS[n] || "var(--l1)";
  const ink = n => INKS[n] || "var(--text)";
  const NAMES = Object.fromEntries(D.levels.map(l => [l.number, l.name]));
  const $ = sel => document.querySelector(sel);
  const $$ = sel => [...document.querySelectorAll(sel)];
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const isMac = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent);
  if (isMac) $$("kbd").forEach(k => { if (k.textContent === "Ctrl K") k.textContent = "⌘ K"; });

  // Links that depend on the repo URL
  $("#gh-link").href = D.repo;
  $("#propose-link").href = D.repo + "/issues/new/choose";

  // Lessons in reading order, with a link to their heading on GitHub
  const slug = s => s.toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, "").trim().replace(/\s/g, "-");
  const LESSONS = D.levels.flatMap(l => l.lessons.map(x => ({
    id: x.id, title: x.title, level: l.number,
    url: l.url.replace("/tree/", "/blob/") + "/README.md#" + slug(`${x.id} ${x.title}`),
  })));
  const LESSON_BY_ID = new Map(LESSONS.map(x => [x.id, x]));
  const domId = id => "lesson-" + String(id).replace(/[^\w-]/g, "-");

  // Progress per lesson, saved only in this browser. Everything works without storage.
  const STORE = "agi-ladder-progress";
  const OLD_STORE = "agi-ladder-climbed";
  const done = new Set();
  function store(fn) { try { return fn(localStorage); } catch { return null; } }
  function loadProgress() {
    const raw = store(s => s.getItem(STORE));
    let ids = [];
    try { ids = raw ? (JSON.parse(raw).done || []) : []; } catch { ids = []; }
    if (!raw) {
      // Earlier versions saved whole levels: turn them into their lessons once.
      let levels = [];
      try { levels = JSON.parse(store(s => s.getItem(OLD_STORE)) || "[]"); } catch { levels = []; }
      if (Array.isArray(levels)) ids = LESSONS.filter(x => levels.includes(x.level)).map(x => x.id);
    }
    if (Array.isArray(ids)) ids.forEach(id => { if (LESSON_BY_ID.has(id)) done.add(id); });
  }
  function saveProgress() {
    store(s => s.setItem(STORE, JSON.stringify({ version: 1, done: [...done], updated: new Date().toISOString() })));
  }
  const here = () => LESSONS.find(x => !done.has(x.id)) || null;

  // The ladder as a map of nodes
  const count = (list, n) => list.filter(x => x.level === n).length;
  const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
  const EXERCISES = D.exercises || [];
  const exercisesFor = n => {
    const list = EXERCISES.filter(e => e.level === n);
    return list.length ? `
          <div class="exercises">
            <p class="ex-head">Exercises that check themselves <span>offline, no API key</span></p>
            <ul>${list.map(e => `
              <li><a href="${esc(e.url)}">${esc(e.title)}</a><code>python scripts/check_exercise.py ${esc(e.id)}</code></li>`).join("")}
            </ul>
          </div>` : "";
  };
  const map = $("#ladder-list");
  map.innerHTML = D.levels.map(l => `
    <li class="lvl" data-level="${l.number}" id="level-${l.number}" style="--c:${color(l.number)};--ink:${ink(l.number)}">
      <div class="lvl-node" aria-hidden="true"><span>${l.number}</span></div>
      <div class="lvl-main">
        <h3 class="lvl-head">
          <button class="lvl-toggle" type="button" aria-expanded="false" aria-controls="level-body-${l.number}">
            <span class="lvl-name"><span class="lvl-kicker">Level ${l.number}</span>${esc(l.name)}</span>
            <span class="lvl-count" data-count="${l.number}"></span>
            <span class="chev" aria-hidden="true"></span>
          </button>
        </h3>
        <p class="lvl-tag">${esc(l.tagline)}</p>
        <div class="lvl-body" id="level-body-${l.number}" hidden>
          <ol class="lessons">
            ${l.lessons.map(x => `
            <li class="lesson" id="${domId(x.id)}" data-lesson="${esc(x.id)}">
              <input type="checkbox" id="chk-${domId(x.id)}" data-check="${esc(x.id)}">
              <label for="chk-${domId(x.id)}"><span class="lid">${esc(x.id)}</span>${esc(x.title)}</label>
              <span class="here-tag">You are here</span>
              <a class="read" href="${esc(LESSON_BY_ID.get(x.id).url)}" aria-label="Read ${esc(x.id)} ${esc(x.title)} on GitHub">Read</a>
            </li>`).join("")}
          </ol>
          ${exercisesFor(l.number)}
          <div class="row">
            <a class="btn small primary" href="${esc(l.url)}">Open the lessons</a>
            <button class="btn small" type="button" data-filter="${l.number}">${plural(count(D.prompts, l.number), "prompt")} · ${plural(count(D.skills, l.number), "skill")}</button>
            <button class="btn small" type="button" data-level-done="${l.number}">Mark level as done</button>
          </div>
        </div>
      </div>
    </li>`).join("");

  // Overview strip: one dot per lesson, for a quick look at the whole ladder
  $("#overview").innerHTML = D.levels.map(l => `
    <div class="ov-level" style="--c:${color(l.number)}">
      <span class="ov-name">${l.number} ${esc(l.name)}</span>
      <span class="ov-dots">${l.lessons.map(x => `<span class="ov-dot" data-goto="${esc(x.id)}" title="${esc(x.id)} ${esc(x.title)}"></span>`).join("")}</span>
    </div>`).join("");

  function setOpen(lvl, open) {
    const btn = lvl.querySelector(".lvl-toggle");
    btn.setAttribute("aria-expanded", String(open));
    lvl.querySelector(".lvl-body").hidden = !open;
    lvl.classList.toggle("open", open);
  }
  const levelEl = n => document.getElementById("level-" + n);

  function render() {
    const next = here();
    const total = LESSONS.length;
    $$(".lesson").forEach(li => {
      const id = li.dataset.lesson;
      const isDone = done.has(id);
      li.classList.toggle("done", isDone);
      li.classList.toggle("here", !!next && next.id === id);
      li.querySelector("input").checked = isDone;
    });
    $$(".ov-dot").forEach(d => {
      d.classList.toggle("done", done.has(d.dataset.goto));
      d.classList.toggle("here", !!next && next.id === d.dataset.goto);
    });
    D.levels.forEach(l => {
      const n = l.lessons.filter(x => done.has(x.id)).length;
      const lvl = levelEl(l.number);
      const pct = l.lessons.length ? Math.round(n / l.lessons.length * 100) : 0;
      lvl.style.setProperty("--p", pct);
      lvl.classList.toggle("complete", n === l.lessons.length && n > 0);
      lvl.querySelector(".lvl-count").textContent = `${n} of ${l.lessons.length}`;
      const btn = lvl.querySelector("[data-level-done]");
      btn.textContent = n === l.lessons.length ? "Mark level as not done" : "Mark level as done";
    });
    $("#progress-fill").style.width = (total ? done.size / total * 100 : 0) + "%";
    $("#progress-text").textContent = done.size === 0
      ? `You have not finished any lesson yet. ${total} lessons are waiting, starting with ${next.id} ${next.title}.`
      : !next ? "You finished the whole ladder. Now help others: contribute a lesson."
      : `You finished ${done.size} of ${total} lessons. You are here: ${next.id} ${next.title}.`;
    $("#continue").textContent = done.size === 0 ? "Start the first lesson" : next ? `Continue at ${next.id}` : "See the ladder";
  }

  function goToLevel(n, focus = true) {
    const lvl = levelEl(n);
    if (!lvl) return;
    setOpen(lvl, true);
    lvl.scrollIntoView({ behavior: reducedMotion.matches ? "auto" : "smooth", block: "start" });
    if (focus) lvl.querySelector(".lvl-toggle").focus({ preventScroll: true });
  }
  function goToLesson(id) {
    const x = LESSON_BY_ID.get(id);
    if (!x) return;
    $("#ladder-list").classList.remove("hide-done");
    $("#hide-done").setAttribute("aria-pressed", "false");
    setOpen(levelEl(x.level), true);
    const li = document.getElementById(domId(id));
    li.scrollIntoView({ behavior: reducedMotion.matches ? "auto" : "smooth", block: "center" });
    li.querySelector("input").focus({ preventScroll: true });
    li.classList.remove("flash"); void li.offsetWidth; li.classList.add("flash");
  }

  map.addEventListener("change", e => {
    const id = e.target.dataset.check;
    if (!id) return;
    e.target.checked ? done.add(id) : done.delete(id);
    saveProgress(); render();
    const l = D.levels.find(v => v.number === LESSON_BY_ID.get(id).level);
    if (e.target.checked && l.lessons.every(x => done.has(x.id))) toast(`Level ${l.number} ${l.name} complete!`);
  });
  map.addEventListener("click", e => {
    const toggle = e.target.closest(".lvl-toggle");
    const filter = e.target.closest("[data-filter]");
    const all = e.target.closest("[data-level-done]");
    if (toggle) { const lvl = toggle.closest(".lvl"); setOpen(lvl, !lvl.classList.contains("open")); return; }
    if (filter) {
      state.level = Number(filter.dataset.filter);
      renderChips(); renderLibrary();
      $("#library").scrollIntoView();
      return;
    }
    if (all) {
      const l = D.levels.find(v => v.number === Number(all.dataset.levelDone));
      const every = l.lessons.every(x => done.has(x.id));
      l.lessons.forEach(x => every ? done.delete(x.id) : done.add(x.id));
      saveProgress(); render();
      if (!every) toast(`Level ${l.number} climbed!`);
    }
  });
  $("#overview").addEventListener("click", e => {
    const dot = e.target.closest("[data-goto]");
    if (dot) goToLesson(dot.dataset.goto);
  });
  $("#expand-all").addEventListener("click", () => $$(".lvl").forEach(l => setOpen(l, true)));
  $("#collapse-all").addEventListener("click", () => $$(".lvl").forEach(l => setOpen(l, false)));
  $("#hide-done").addEventListener("click", e => {
    const on = map.classList.toggle("hide-done");
    e.currentTarget.setAttribute("aria-pressed", String(on));
  });
  $("#continue").addEventListener("click", () => {
    const next = here();
    next ? goToLesson(next.id) : goToLevel(D.levels[D.levels.length - 1].number);
  });
  document.addEventListener("click", e => {
    const link = e.target.closest("[data-goto-level]");
    if (link) { e.preventDefault(); goToLevel(Number(link.dataset.gotoLevel)); }
  });

  // Export, import and clear progress
  function exportProgress() {
    const blob = new Blob([JSON.stringify({ version: 1, done: [...done], exported: new Date().toISOString() }, null, 2)], { type: "application/json" });
    const a = Object.assign(document.createElement("a"), { href: URL.createObjectURL(blob), download: "agi-ladder-progress.json" });
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    toast("Progress exported.");
  }
  $("#progress-export").addEventListener("click", exportProgress);
  $("#progress-import").addEventListener("change", async e => {
    const file = e.target.files && e.target.files[0];
    if (!file) return;
    try {
      if (file.size > 200000) throw new Error("too big");
      const data = JSON.parse(await file.text());
      const ids = Array.isArray(data) ? data : data.done;
      if (!Array.isArray(ids)) throw new Error("no list");
      done.clear();
      ids.forEach(id => { if (LESSON_BY_ID.has(id)) done.add(id); });
      saveProgress(); render();
      toast(`Imported ${done.size} finished lessons.`);
    } catch {
      toast("That file is not an AGI Ladder progress file.");
    }
    e.target.value = "";
  });
  $("#progress-clear").addEventListener("click", () => {
    if (!done.size) { toast("Nothing to clear."); return; }
    if (!window.confirm("Clear your progress in this browser?")) return;
    done.clear();
    store(s => { s.removeItem(STORE); s.removeItem(OLD_STORE); });
    saveProgress(); render();
    toast("Progress cleared.");
  });

  // Hero: an agent run that loops plan, tool, observation and a fresh context review
  const RUN = [
    { phase: "plan", who: "worker", ctx: 2, text: "Goal: make tests/test_parser.py pass without touching its asserts." },
    { phase: "plan", who: "worker", ctx: 3, text: "Plan: run the test, read the code, change the smallest thing, run it again." },
    { phase: "tool", who: "worker", ctx: 4, text: 'run_tests("tests/test_parser.py")' },
    { phase: "obs", who: "worker", ctx: 9, text: '1 failed: expected "a, b" but got "a,b"' },
    { phase: "tool", who: "worker", ctx: 10, text: 'read_file("parser.py", lines="38:46")' },
    { phase: "obs", who: "worker", ctx: 16, text: 'line 42 joins the items with ","' },
    { phase: "tool", who: "worker", ctx: 17, text: 'edit_file("parser.py", line=42, new=\'", ".join(items)\')' },
    { phase: "obs", who: "worker", ctx: 19, text: "12 passed in 0.4s" },
    { phase: "review", who: "reviewer", ctx: 1, text: "New session. Reads only the goal and the diff, not the history." },
    { phase: "review", who: "reviewer", ctx: 2, text: "Verdict: approve. Missing case: an empty list. Add one test." },
    { phase: "plan", who: "worker", ctx: 20, text: "Add the test, run the whole suite, report back." },
  ];
  const LABELS = { plan: "plan", tool: "tool", obs: "observe", review: "review" };
  const MAX_CTX = 24;
  const log = $("#console-log");
  const consoleToggle = $("#console-toggle");
  const run = { step: 0, char: 0, timer: 0, paused: false, visible: true, ctx: { worker: 0, reviewer: 0 } };

  function setAgents(active, phase) {
    $$(".phases li").forEach(li => li.classList.toggle("on", li.dataset.phase === phase));
    $$(".agent").forEach(a => a.classList.toggle("on", a.dataset.agent === active));
    ["worker", "reviewer"].forEach(who => {
      const k = run.ctx[who];
      $("#meter-" + who).style.width = Math.min(100, k / MAX_CTX * 100) + "%";
      $("#ctx-" + who).textContent = who === "reviewer" && k === 0 ? "fresh" : `${k}k tokens`;
    });
  }
  function lineEl(s) {
    const li = document.createElement("li");
    li.className = "ln " + s.phase;
    li.innerHTML = `<span class="tag">${LABELS[s.phase]}</span><span class="who">${s.who}</span><span class="txt"></span>`;
    return li;
  }
  function renderStatic() {
    clearTimeout(run.timer);
    log.innerHTML = "";
    RUN.forEach(s => { const li = lineEl(s); li.querySelector(".txt").textContent = s.text; log.appendChild(li); run.ctx[s.who] = s.ctx; });
    setAgents(null, null);
  }
  function tick() {
    if (run.paused || !run.visible) return;
    if (run.step >= RUN.length) {
      run.timer = setTimeout(() => {
        log.innerHTML = ""; run.step = 0; run.char = 0; run.ctx = { worker: 0, reviewer: 0 };
        setAgents(null, null); tick();
      }, 3200);
      return;
    }
    const s = RUN[run.step];
    if (run.char === 0) {
      log.appendChild(lineEl(s));
      if (s.who === "reviewer" && (run.step === 0 || RUN[run.step - 1].who !== "reviewer")) run.ctx.reviewer = 0;
      setAgents(s.who, s.phase);
      while (log.children.length > 9) log.firstElementChild.remove();
    }
    run.char += 2;
    log.lastElementChild.querySelector(".txt").textContent = s.text.slice(0, run.char);
    log.lastElementChild.classList.add("typing");
    if (run.char >= s.text.length) {
      log.lastElementChild.classList.remove("typing");
      run.ctx[s.who] = s.ctx; setAgents(s.who, s.phase);
      run.step++; run.char = 0;
      run.timer = setTimeout(tick, s.phase === "obs" ? 900 : 600);
    } else {
      run.timer = setTimeout(tick, 22);
    }
  }
  function startConsole() {
    clearTimeout(run.timer);
    if (reducedMotion.matches) {
      consoleToggle.hidden = true;
      renderStatic();
      return;
    }
    consoleToggle.hidden = false;
    tick();
  }
  consoleToggle.addEventListener("click", () => {
    run.paused = !run.paused;
    consoleToggle.setAttribute("aria-pressed", String(run.paused));
    consoleToggle.textContent = run.paused ? "Play" : "Pause";
    clearTimeout(run.timer);
    if (!run.paused) tick();
  });
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(entries => {
      const was = run.visible;
      run.visible = entries[0].isIntersecting && !document.hidden;
      if (run.visible && !was && !reducedMotion.matches) { clearTimeout(run.timer); tick(); }
    }).observe($(".console"));
  }
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) { run.visible = false; clearTimeout(run.timer); }
    else if (!reducedMotion.matches) { run.visible = true; clearTimeout(run.timer); tick(); }
  });
  reducedMotion.addEventListener("change", () => { log.innerHTML = ""; run.step = 0; run.char = 0; run.ctx = { worker: 0, reviewer: 0 }; startConsole(); });

  // Quiz
  const QUESTIONS = [
    "Do you get the answer you want from a chatbot on the first or second try, most of the time?",
    "Do you know when to make a model reason step by step, and how to check its reasoning?",
    "Have you built an agent that uses tools (or MCP) to finish a task on its own?",
    "Have you run a loop that generates, tests and improves results against a real evaluator?",
    "Have you designed a team of agents with roles, handoffs, reviews and human approval gates?",
  ];
  let qi = 0;
  function renderQuiz() {
    const box = $("#quiz-box");
    if (qi >= QUESTIONS.length) {
      box.innerHTML = `<p class="step">Result</p><p class="result-level grad">You are at the top.</p>
        <p>You know the whole ladder. Share what you know: <a href="${esc(D.repo)}/blob/main/CONTRIBUTING.md">write a lesson</a>.</p>
        <button class="btn small" id="quiz-again">Start again</button>`;
    } else {
      box.innerHTML = `<p class="step">Question ${qi + 1} of ${QUESTIONS.length}</p><p class="q">${QUESTIONS[qi]}</p>
        <div class="answers"><button class="btn primary" id="quiz-yes">Yes</button><button class="btn" id="quiz-no">Not yet</button></div>`;
      $("#quiz-yes").onclick = () => { qi++; renderQuiz(); $("#quiz-yes")?.focus(); };
      $("#quiz-no").onclick = () => showLevel(qi + 1);
    }
    const again = $("#quiz-again");
    if (again) again.onclick = () => { qi = 0; renderQuiz(); };
  }
  function showLevel(n) {
    const l = D.levels.find(x => x.number === n);
    $("#quiz-box").innerHTML = `<p class="step">Result</p>
      <p class="result-level" style="color:${ink(n)}">Start at Level ${n}: ${esc(l.name)}</p>
      <p>${esc(l.tagline)}</p>
      <div class="answers"><a class="btn primary" href="${esc(l.url)}">Open Level ${n}</a>
      <button class="btn" id="quiz-map">Show it on the ladder</button>
      <button class="btn" id="quiz-again">Start again</button></div>`;
    $("#quiz-again").onclick = () => { qi = 0; renderQuiz(); };
    $("#quiz-map").onclick = () => goToLevel(n);
  }

  // Library
  const state = { tab: "prompts", level: 0, q: "" };
  function renderChips() {
    const chips = [{ n: 0, label: "All" }, ...D.levels.map(l => ({ n: l.number, label: `${l.number} ${l.name}` }))];
    $("#level-chips").innerHTML = chips.map(c =>
      `<button class="chip ${state.level === c.n ? "active" : ""}" aria-pressed="${state.level === c.n}" data-level="${c.n}" style="--c:${COLORS[c.n] || "var(--text)"}">${esc(c.label)}</button>`).join("");
  }
  $("#level-chips").addEventListener("click", e => {
    const chip = e.target.closest(".chip");
    if (!chip) return;
    state.level = Number(chip.dataset.level);
    renderChips(); renderLibrary();
  });
  $$(".tab").forEach(t => t.addEventListener("click", () => {
    state.tab = t.dataset.tab;
    $$(".tab").forEach(x => { x.classList.toggle("active", x === t); x.setAttribute("aria-selected", String(x === t)); });
    renderLibrary();
  }));
  $("#search").addEventListener("input", e => { state.q = e.target.value.trim().toLowerCase(); renderLibrary(); });

  function items() {
    const list = state.tab === "prompts"
      ? D.prompts.map(p => ({ title: p.title, level: p.level, text: p.summary, tags: p.tags, copy: p.prompt, url: p.url }))
      : D.skills.map(s => ({ title: s.name, level: s.level, text: s.description, tags: ["skill"], copy: s.content, url: s.url }));
    return list.filter(x => (!state.level || x.level === state.level) &&
      (!state.q || [x.title, x.text, x.tags.join(" "), x.copy].join(" ").toLowerCase().includes(state.q)));
  }
  let current = [];
  function renderLibrary() {
    current = items();
    $("#library-empty").hidden = current.length > 0;
    $("#library-grid").innerHTML = current.map((x, i) => `
      <article class="card" style="--c:${color(x.level)}">
        <span class="badge">Level ${x.level} · ${esc(NAMES[x.level] || "")}</span>
        <h3>${esc(x.title)}</h3>
        <p>${esc(x.text)}</p>
        <div class="tags">${x.tags.map(t => `<span>${esc(t)}</span>`).join("")}</div>
        <pre>${esc(x.copy)}</pre>
        <div class="actions">
          <button class="btn small primary" data-copy="${i}">${state.tab === "prompts" ? "Copy prompt" : "Copy SKILL.md"}</button>
          <button class="btn small" data-peek="${i}" aria-expanded="false">Preview</button>
          <a class="btn small" href="${esc(x.url)}">View on GitHub</a>
        </div>
      </article>`).join("");
  }
  async function copyText(text) {
    try { await navigator.clipboard.writeText(text); }
    catch {
      const area = Object.assign(document.createElement("textarea"), { value: text });
      document.body.appendChild(area); area.select(); document.execCommand("copy"); area.remove();
    }
  }
  $("#library-grid").addEventListener("click", async e => {
    const copy = e.target.closest("[data-copy]");
    const peek = e.target.closest("[data-peek]");
    if (copy) {
      await copyText(current[Number(copy.dataset.copy)].copy);
      toast("Copied. Paste it into your AI tool.");
    }
    if (peek) {
      const card = peek.closest(".card");
      const open = card.classList.toggle("expanded");
      peek.textContent = open ? "Hide" : "Preview";
      peek.setAttribute("aria-expanded", String(open));
    }
  });

  // Awesome
  $("#awesome-list").innerHTML = D.awesome.map(s => `
    <div class="aw"><h3>${esc(s.section)}</h3><ul>
      ${s.items.map(i => `<li><a href="${esc(i.url)}" rel="noopener">${esc(i.name)}</a><span>${esc(i.why)}</span></li>`).join("")}
    </ul></div>`).join("");

  // Command palette: Ctrl K, Cmd K or / to search everything
  const palette = $("#palette");
  const pInput = $("#palette-input");
  const pList = $("#palette-list");
  const ACTIONS = [
    { title: "Continue where you left off", hint: "Jump to your next lesson", run: () => $("#continue").click() },
    { title: "Find your level", hint: "Five question quiz", run: () => { $("#quiz").scrollIntoView(); $("#quiz-box button")?.focus({ preventScroll: true }); } },
    { title: "Switch theme", hint: "Light or dark", run: () => themeToggle?.click() },
    { title: "Export progress", hint: "Download a JSON file", run: exportProgress },
    { title: "Open the repo on GitHub", hint: "Source, issues and contributing", run: () => { location.href = D.repo; } },
  ];
  const ENTRIES = [
    ...ACTIONS.map(a => ({ group: "Actions", ...a, key: a.title })),
    ...LESSONS.map(x => ({ group: "Lessons", title: `${x.id} ${x.title}`, hint: `Level ${x.level} ${NAMES[x.level]}`, level: x.level, key: `${x.id} ${x.title} ${NAMES[x.level]}`, run: () => goToLesson(x.id) })),
    ...D.levels.map(l => ({ group: "Levels", title: `Level ${l.number} ${l.name}`, hint: l.tagline, level: l.number, key: `level ${l.number} ${l.name} ${l.tagline}`, run: () => goToLevel(l.number) })),
    ...D.prompts.map(p => ({ group: "Prompts", title: p.title, hint: "Enter copies the prompt", level: p.level, key: `${p.title} ${p.summary} ${p.tags.join(" ")}`, run: () => copyText(p.prompt).then(() => toast(`Copied "${p.title}". Paste it into your AI tool.`)) })),
    ...EXERCISES.map(e => ({ group: "Exercises", title: e.title, hint: "Enter copies the check command", level: e.level, key: `${e.title} ${e.summary} exercise check`, run: () => copyText(`python scripts/check_exercise.py ${e.id}`).then(() => toast(`Copied the check command for "${e.title}".`)) })),
    ...D.skills.map(s => ({ group: "Skills", title: s.name, hint: "Enter copies SKILL.md", level: s.level, key: `${s.name} ${s.description}`, run: () => copyText(s.content).then(() => toast(`Copied ${s.name}. Save it as SKILL.md.`)) })),
    ...D.awesome.flatMap(sec => sec.items.map(i => ({ group: "Resources", title: i.name, hint: sec.section, key: `${i.name} ${i.why} ${sec.section}`, run: () => { location.href = i.url; } }))),
  ].map(e => ({ ...e, hay: e.key.toLowerCase() }));
  const GROUP_LIMIT = 8;
  let results = [];
  let active = 0;
  let lastFocus = null;

  function search(q) {
    const words = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length) {
      const next = here();
      const lessons = ENTRIES.filter(e => e.group === "Lessons");
      const start = next ? lessons.findIndex(e => e.title.startsWith(next.id + " ")) : 0;
      return [...ENTRIES.filter(e => e.group === "Actions"), ...lessons.slice(Math.max(0, start), start + 5)];
    }
    const scored = ENTRIES.map(e => {
      if (!words.every(w => e.hay.includes(w))) return null;
      const t = e.title.toLowerCase();
      let score = 0;
      words.forEach(w => { if (t.startsWith(w)) score += 3; else if (t.includes(w)) score += 2; });
      return { e, score };
    }).filter(Boolean).sort((a, b) => b.score - a.score);
    const out = [];
    const per = {};
    const order = ["Lessons", "Levels", "Exercises", "Prompts", "Skills", "Resources", "Actions"];
    scored.forEach(({ e }) => { (per[e.group] = per[e.group] || []).length < GROUP_LIMIT && per[e.group].push(e); });
    order.forEach(g => out.push(...(per[g] || [])));
    return out;
  }
  function renderPalette() {
    results = search(pInput.value);
    active = Math.min(active, Math.max(0, results.length - 1));
    let group = "";
    pList.innerHTML = results.length ? results.map((e, i) => {
      const head = e.group !== group ? `<li class="p-group" role="presentation">${esc(e.group)}</li>` : "";
      group = e.group;
      const dot = e.level ? `<span class="p-dot" style="--c:${color(e.level)}" aria-hidden="true"></span>` : `<span class="p-dot none" aria-hidden="true"></span>`;
      const doneMark = e.group === "Lessons" && done.has(e.title.split(" ")[0]) ? `<span class="p-done">done</span>` : "";
      return `${head}<li class="p-item" role="option" id="p-opt-${i}" data-i="${i}" aria-selected="${i === active}">
        ${dot}<span class="p-text"><span class="p-title">${esc(e.title)}</span><span class="p-hint">${esc(e.hint || "")}</span></span>${doneMark}</li>`;
    }).join("") : `<li class="p-empty" role="presentation">No results. Try fewer words.</li>`;
    if (results.length) pInput.setAttribute("aria-activedescendant", `p-opt-${active}`);
    else pInput.removeAttribute("aria-activedescendant");
    $("#palette-status").textContent = results.length ? `${results.length} results` : "No results";
  }
  function moveActive(delta) {
    if (!results.length) return;
    active = (active + delta + results.length) % results.length;
    $$(".p-item").forEach(li => li.setAttribute("aria-selected", String(Number(li.dataset.i) === active)));
    pInput.setAttribute("aria-activedescendant", `p-opt-${active}`);
    document.getElementById(`p-opt-${active}`)?.scrollIntoView({ block: "nearest" });
  }
  function openPalette() {
    if (palette.open) return;
    lastFocus = document.activeElement;
    pInput.value = ""; active = 0;
    renderPalette();
    if (typeof palette.showModal === "function") palette.showModal(); else palette.setAttribute("open", "");
    pInput.focus();
  }
  function closePalette(restore = true) {
    if (typeof palette.close === "function") palette.close(); else palette.removeAttribute("open");
    if (restore && lastFocus && document.contains(lastFocus)) lastFocus.focus({ preventScroll: true });
  }
  function choose(i) {
    const e = results[i];
    if (!e) return;
    closePalette(false);
    e.run();
  }
  pInput.addEventListener("input", () => { active = 0; renderPalette(); });
  pInput.addEventListener("keydown", e => {
    if (e.key === "ArrowDown") { e.preventDefault(); moveActive(1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); moveActive(-1); }
    else if (e.key === "Enter") { e.preventDefault(); choose(active); }
  });
  pList.addEventListener("click", e => { const li = e.target.closest(".p-item"); if (li) choose(Number(li.dataset.i)); });
  pList.addEventListener("mousemove", e => {
    const li = e.target.closest(".p-item");
    if (li && Number(li.dataset.i) !== active) moveActive(Number(li.dataset.i) - active);
  });
  palette.addEventListener("click", e => { if (e.target === palette) closePalette(); });
  palette.addEventListener("cancel", e => { e.preventDefault(); closePalette(); });
  $("#palette-close").addEventListener("click", () => closePalette());
  $("#palette-open").addEventListener("click", openPalette);
  $$("[data-open-palette]").forEach(b => b.addEventListener("click", openPalette));
  document.addEventListener("keydown", e => {
    const typing = e.target.closest && e.target.closest("input:not([type=checkbox]):not([type=radio]), textarea, select, [contenteditable='true']");
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); palette.open ? closePalette() : openPalette(); }
    else if (e.key === "/" && !typing && !palette.open && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); openPalette(); }
  });

  let toastTimer;
  function toast(msg) {
    const t = $("#toast");
    t.textContent = msg; t.classList.add("show");
    clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove("show"), 2200);
  }

  loadProgress();
  render();
  const start = here();
  setOpen(levelEl(start ? start.level : D.levels[0].number), true);
  $$(".tab").forEach(x => x.setAttribute("aria-selected", String(x.classList.contains("active"))));
  renderChips(); renderLibrary(); renderQuiz();
  startConsole();
})();

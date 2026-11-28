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
  const NAMES = Object.fromEntries(D.levels.map(l => [l.number, l.name]));
  const STORE = "agi-ladder-climbed";
  const $ = sel => document.querySelector(sel);
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // Links that depend on the repo URL
  $("#gh-link").href = D.repo;
  $("#propose-link").href = D.repo + "/issues/new/choose";

  // Progress (saved only in this browser)
  let saved = [];
  try { saved = JSON.parse(localStorage.getItem(STORE) || "[]"); } catch { saved = []; }
  const climbed = new Set(Array.isArray(saved) ? saved.filter(n => [1, 2, 3, 4, 5].includes(n)) : []);
  function saveProgress() {
    localStorage.setItem(STORE, JSON.stringify([...climbed]));
    const n = climbed.size;
    $("#progress-fill").style.width = (n / 5 * 100) + "%";
    $("#progress-text").textContent = n === 0 ? "You have not climbed any level yet."
      : n === 5 ? "You climbed the whole ladder. Now help others: contribute a lesson."
      : `You climbed ${n} of 5 levels. Next: Level ${nextLevel()} ${NAMES[nextLevel()]}.`;
    document.querySelectorAll(".rung").forEach(r => r.classList.toggle("done", climbed.has(Number(r.dataset.level))));
  }
  const nextLevel = () => [1, 2, 3, 4, 5].find(n => !climbed.has(n)) || 5;

  // Ladder
  const count = (list, n) => list.filter(x => x.level === n).length;
  $("#ladder-list").innerHTML = D.levels.map(l => `
    <article class="rung" tabindex="0" data-level="${l.number}" style="--c:${COLORS[l.number]}" aria-expanded="false">
      <div class="rung-head">
        <div class="rung-num">${l.number}</div>
        <div class="rung-title"><h3>${esc(l.name)}</h3><p>${esc(l.tagline)}</p></div>
        <div class="rung-meta">${l.lessons.length} lessons<br>${count(D.prompts, l.number)} prompts · ${count(D.skills, l.number)} skills</div>
      </div>
      <div class="rung-body">
        <ol>${l.lessons.map(x => `<li>${esc(x.title)}</li>`).join("")}</ol>
        <div class="row">
          <a class="btn small primary" href="${esc(l.url)}">Open the lessons</a>
          <button class="btn small" data-filter="${l.number}">Prompts and skills</button>
          <button class="btn small" data-climb="${l.number}">Mark as climbed</button>
        </div>
      </div>
    </article>`).join("");

  $("#ladder-list").addEventListener("click", e => {
    const climb = e.target.closest("[data-climb]");
    const filter = e.target.closest("[data-filter]");
    if (climb) {
      const n = Number(climb.dataset.climb);
      climbed.has(n) ? climbed.delete(n) : climbed.add(n);
      climb.textContent = climbed.has(n) ? "Climbed ✓" : "Mark as climbed";
      saveProgress();
      if (climbed.has(n)) toast(`Level ${n} climbed!`);
      return;
    }
    if (filter) {
      state.level = Number(filter.dataset.filter);
      renderChips(); renderLibrary();
      $("#library").scrollIntoView();
      return;
    }
    if (e.target.closest("a")) return;
    const rung = e.target.closest(".rung");
    if (rung) toggleRung(rung);
  });
  $("#ladder-list").addEventListener("keydown", e => {
    if ((e.key === "Enter" || e.key === " ") && e.target.classList.contains("rung")) { e.preventDefault(); toggleRung(e.target); }
  });
  function toggleRung(rung) {
    const open = rung.classList.toggle("open");
    rung.setAttribute("aria-expanded", String(open));
    const btn = rung.querySelector("[data-climb]");
    btn.textContent = climbed.has(Number(rung.dataset.level)) ? "Climbed ✓" : "Mark as climbed";
  }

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
      $("#quiz-yes").onclick = () => { qi++; renderQuiz(); };
      $("#quiz-no").onclick = () => showLevel(qi + 1);
    }
    const again = $("#quiz-again");
    if (again) again.onclick = () => { qi = 0; renderQuiz(); };
  }
  function showLevel(n) {
    const l = D.levels.find(x => x.number === n);
    $("#quiz-box").innerHTML = `<p class="step">Result</p>
      <p class="result-level" style="color:${COLORS[n]}">Start at Level ${n}: ${esc(l.name)}</p>
      <p>${esc(l.tagline)}</p>
      <div class="answers"><a class="btn primary" href="${esc(l.url)}">Open Level ${n}</a>
      <button class="btn" id="quiz-again">Start again</button></div>`;
    $("#quiz-again").onclick = () => { qi = 0; renderQuiz(); };
  }

  // Library
  const state = { tab: "prompts", level: 0, q: "" };
  function renderChips() {
    const chips = [{ n: 0, label: "All" }, ...D.levels.map(l => ({ n: l.number, label: `${l.number} ${l.name}` }))];
    $("#level-chips").innerHTML = chips.map(c =>
      `<button class="chip ${state.level === c.n ? "active" : ""}" data-level="${c.n}" style="--c:${COLORS[c.n] || "var(--text)"}">${esc(c.label)}</button>`).join("");
  }
  $("#level-chips").addEventListener("click", e => {
    const chip = e.target.closest(".chip");
    if (!chip) return;
    state.level = Number(chip.dataset.level);
    renderChips(); renderLibrary();
  });
  document.querySelectorAll(".tab").forEach(t => t.addEventListener("click", () => {
    state.tab = t.dataset.tab;
    document.querySelectorAll(".tab").forEach(x => x.classList.toggle("active", x === t));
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
      <article class="card" style="--c:${COLORS[x.level]}">
        <span class="badge">Level ${x.level} · ${esc(NAMES[x.level] || "")}</span>
        <h3>${esc(x.title)}</h3>
        <p>${esc(x.text)}</p>
        <div class="tags">${x.tags.map(t => `<span>${esc(t)}</span>`).join("")}</div>
        <pre>${esc(x.copy)}</pre>
        <div class="actions">
          <button class="btn small primary" data-copy="${i}">${state.tab === "prompts" ? "Copy prompt" : "Copy SKILL.md"}</button>
          <button class="btn small" data-peek="${i}">Preview</button>
          <a class="btn small" href="${esc(x.url)}">View on GitHub</a>
        </div>
      </article>`).join("");
  }
  $("#library-grid").addEventListener("click", async e => {
    const copy = e.target.closest("[data-copy]");
    const peek = e.target.closest("[data-peek]");
    if (copy) {
      const text = current[Number(copy.dataset.copy)].copy;
      try { await navigator.clipboard.writeText(text); }
      catch {
        const area = Object.assign(document.createElement("textarea"), { value: text });
        document.body.appendChild(area); area.select(); document.execCommand("copy"); area.remove();
      }
      toast("Copied. Paste it into your AI tool.");
    }
    if (peek) {
      const card = peek.closest(".card");
      card.classList.toggle("expanded");
      peek.textContent = card.classList.contains("expanded") ? "Hide" : "Preview";
    }
  });

  // Awesome
  $("#awesome-list").innerHTML = D.awesome.map(s => `
    <div class="aw"><h3>${esc(s.section)}</h3><ul>
      ${s.items.map(i => `<li><a href="${esc(i.url)}" rel="noopener">${esc(i.name)}</a><span>${esc(i.why)}</span></li>`).join("")}
    </ul></div>`).join("");

  let toastTimer;
  function toast(msg) {
    const t = $("#toast");
    t.textContent = msg; t.classList.add("show");
    clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove("show"), 1800);
  }

  renderChips(); renderLibrary(); renderQuiz(); saveProgress();
})();

/* Detailed Walkthrough Viewer — /a/ */
(() => {
  "use strict";

  const STORAGE_THEME = "nmdevteam_cyberlabs_theme_v1";
  let allItems = [];
  let toastTimer = null;

  const el = {
    themeToggle: document.getElementById("themeToggle"),
    themeIcon: document.getElementById("themeIcon"),
    searchInput: document.getElementById("searchInput"),
    moduleFilter: document.getElementById("moduleFilter"),
    difficultyFilter: document.getElementById("difficultyFilter"),
    styleFilter: document.getElementById("styleFilter"),
    flagFilter: document.getElementById("flagFilter"),
    clearFiltersBtn: document.getElementById("clearFiltersBtn"),
    expandAllBtn: document.getElementById("expandAllBtn"),
    collapseAllBtn: document.getElementById("collapseAllBtn"),
    resultsCount: document.getElementById("resultsCount"),
    guideList: document.getElementById("guideList"),
    toast: document.getElementById("toast"),
  };

  function initTheme() {
    const saved = localStorage.getItem(STORAGE_THEME);
    const theme = saved === "light" || saved === "dark" ? saved : "dark";
    applyTheme(theme);
    el.themeToggle.addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
      localStorage.setItem(STORAGE_THEME, next);
    });
  }

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    el.themeIcon.className = theme === "dark" ? "bx bx-sun" : "bx bx-moon";
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function formatInline(text) {
    return escapeHtml(text)
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/`([^`]+)`/g, "<code>$1</code>");
  }

  function difficultyClass(diff) {
    const d = (diff || "").toLowerCase();
    if (d.includes("advanced")) return "badge-advanced";
    if (d.includes("intermediate")) return "badge-mid";
    return "badge-beginner";
  }

  function showToast(msg) {
    clearTimeout(toastTimer);
    el.toast.innerHTML = `<i class="bx bx-check-circle"></i><span>${escapeHtml(msg)}</span>`;
    el.toast.hidden = false;
    toastTimer = setTimeout(() => { el.toast.hidden = true; }, 2200);
  }

  function populateModules() {
    const map = new Map();
    for (const item of allItems) {
      if (!map.has(item.moduleNum)) map.set(item.moduleNum, item.module);
    }
    const sorted = [...map.entries()].sort((a, b) => a[0].localeCompare(b[0]));
    el.moduleFilter.innerHTML = `<option value="">All Modules (${sorted.length})</option>` +
      sorted.map(([num, label]) => `<option value="${escapeHtml(num)}">${escapeHtml(label)}</option>`).join("");
  }

  function getFiltered() {
    const q = el.searchInput.value.trim().toLowerCase();
    const mod = el.moduleFilter.value;
    const diff = el.difficultyFilter.value;
    const style = el.styleFilter.value;

    return allItems.filter((item) => {
      if (mod && item.moduleNum !== mod) return false;
      if (diff && item.difficulty !== diff) return false;
      if (style && item.style !== style) return false;
      if (q) {
        const hay = `${item.id} lab${item.id} lab ${item.id} ${item.title} ${item.module} ${item.style} ${item.target} ${item.summary} ${item.commands.join(" ")}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }

  function render() {
    const items = getFiltered();
    const masked = el.flagFilter.value === "blur";
    el.resultsCount.textContent = `Showing ${items.length} / ${allItems.length}`;

    if (items.length === 0) {
      el.guideList.innerHTML = `
        <div class="empty-state">
          <i class="bx bx-search-alt"></i>
          <strong>No matching labs found</strong>
          <span>Try clearing your search or adjusting filters.</span>
        </div>`;
      return;
    }

    el.guideList.innerHTML = items.map((item, idx) => {
      const idPad = String(item.id).padStart(3, "0");
      const openAttr = idx < 2 && !el.searchInput.value.trim() ? "open" : "";
      const flagStyle = masked ? "filter: blur(6px); user-select: none;" : "";

      const stepsHtml = item.steps
        .map((s) => `<li>${formatInline(s)}</li>`)
        .join("");

      const cmdsHtml = item.commands
        .map((c) => `
          <div class="code-box">
            <code>${escapeHtml(c)}</code>
            <button type="button" class="btn btn-sm btn-secondary js-copy" data-copy="${escapeHtml(c)}" title="Copy command">
              <i class="bx bx-copy"></i>
            </button>
          </div>`)
        .join("");

      return `
        <details class="guide-card glass" ${openAttr}>
          <summary class="guide-summary">
            <div class="guide-summary-left">
              <span class="lab-id">LAB ${idPad}</span>
              <span class="guide-summary-title">${escapeHtml(item.title)}</span>
            </div>
            <div class="guide-summary-right">
              <span class="badge ${difficultyClass(item.difficulty)}">${escapeHtml(item.difficulty)}</span>
              <span class="badge badge-style">${escapeHtml(item.style)}</span>
              <i class="bx bx-chevron-down guide-chevron"></i>
            </div>
          </summary>

          <div class="guide-body">
            <p class="guide-overview">${formatInline(item.summary)}</p>

            <div class="guide-meta-row">
              <span><i class="bx bx-grid-alt"></i> Module ${escapeHtml(item.module)}</span>
              <span><i class="bx bx-target-lock"></i> Target: <code>${escapeHtml(item.target)}</code></span>
              <span><i class="bx bx-download"></i> <a href="../downloads/${escapeHtml(item.folder)}.zip" download style="color:var(--accent);text-decoration:underline;">${escapeHtml(item.folder)}.zip</a></span>
            </div>

            <div class="guide-grid">
              <div class="guide-block">
                <h4><i class="bx bx-list-ol"></i> Step-by-Step Walkthrough</h4>
                <ol class="setup-list">${stepsHtml}</ol>
              </div>
              <div class="guide-block">
                <h4><i class="bx bx-terminal"></i> Commands</h4>
                <div class="cmd-stack">${cmdsHtml}</div>
              </div>
            </div>

            <div class="flag-banner">
              <div class="flag-banner-left">
                <i class="bx bx-flag"></i>
                <code class="flag-code" style="${flagStyle}">${escapeHtml(item.flag)}</code>
              </div>
              <button type="button" class="btn btn-sm btn-primary js-copy" data-copy="${escapeHtml(item.flag)}">
                <i class="bx bx-copy"></i> Copy Flag
              </button>
            </div>

            <div class="remediation-box">
              <i class="bx bx-shield-quarter"></i>
              <div><strong>Defensive Takeaway:</strong> ${escapeHtml(item.remediation)}</div>
            </div>
          </div>
        </details>`;
    }).join("");
  }

  function bindEvents() {
    [el.searchInput, el.moduleFilter, el.difficultyFilter, el.styleFilter, el.flagFilter].forEach((node) => {
      node.addEventListener("input", render);
      node.addEventListener("change", render);
    });

    el.clearFiltersBtn.addEventListener("click", () => {
      el.searchInput.value = "";
      el.moduleFilter.value = "";
      el.difficultyFilter.value = "";
      el.styleFilter.value = "";
      el.flagFilter.value = "show";
      render();
    });

    el.expandAllBtn.addEventListener("click", () => {
      el.guideList.querySelectorAll("details.guide-card").forEach((d) => { d.open = true; });
    });

    el.collapseAllBtn.addEventListener("click", () => {
      el.guideList.querySelectorAll("details.guide-card").forEach((d) => { d.open = false; });
    });

    el.guideList.addEventListener("click", async (e) => {
      const btn = e.target.closest(".js-copy");
      if (!btn) return;
      const value = btn.dataset.copy || "";
      try {
        await navigator.clipboard.writeText(value);
        showToast("Copied to clipboard!");
      } catch {
        showToast("Copy failed — select manually.");
      }
    });
  }

  async function init() {
    initTheme();
    bindEvents();
    try {
      const res = await fetch("data.json?v=20270101b", { cache: "no-store" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const payload = await res.json();
      allItems = Array.isArray(payload.items) ? payload.items : [];
      populateModules();
      render();
    } catch (err) {
      el.guideList.innerHTML = `
        <div class="empty-state">
          <i class="bx bx-error-circle"></i>
          <strong>Unable to load data</strong>
          <span>${escapeHtml(err.message)}</span>
        </div>`;
    }
  }

  init();
})();

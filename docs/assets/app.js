/* ============================================================
   Cyber Security & Ethical Hacking Labs — Interactive App
   Offline SHA-256 Flag Checker + Per-Lab ZIP Downloader
   ============================================================ */

(() => {
  "use strict";

  const STORAGE_SOLVED = "nmdevteam_cyberlabs_solved_v1";
  const STORAGE_THEME = "nmdevteam_cyberlabs_theme_v1";

  let allLabs = [];
  let solvedSet = loadSolved();
  let activeModalLab = null;
  let toastTimer = null;

  // DOM refs
  const el = {
    themeToggle: document.getElementById("themeToggle"),
    themeIcon: document.getElementById("themeIcon"),
    headerProgress: document.getElementById("headerProgress"),
    progressPercent: document.getElementById("progressPercent"),
    progressBarTrack: document.getElementById("progressBarTrack"),
    progressFill: document.getElementById("progressFill"),
    progressCountText: document.getElementById("progressCountText"),
    resetProgressBtn: document.getElementById("resetProgressBtn"),

    labSelect: document.getElementById("labSelect"),
    flagForm: document.getElementById("flagForm"),
    flagInput: document.getElementById("flagInput"),
    flagResult: document.getElementById("flagResult"),

    searchInput: document.getElementById("searchInput"),
    moduleFilter: document.getElementById("moduleFilter"),
    difficultyFilter: document.getElementById("difficultyFilter"),
    styleFilter: document.getElementById("styleFilter"),
    statusFilter: document.getElementById("statusFilter"),
    clearFiltersBtn: document.getElementById("clearFiltersBtn"),
    resultsCount: document.getElementById("resultsCount"),
    labsGrid: document.getElementById("labsGrid"),

    modal: document.getElementById("labModal"),
    modalBadges: document.getElementById("modalBadges"),
    modalTitle: document.getElementById("modalTitle"),
    modalModule: document.getElementById("modalModule"),
    modalCommand: document.getElementById("modalCommand"),
    copyCommandBtn: document.getElementById("copyCommandBtn"),
    modalSetupList: document.getElementById("modalSetupList"),
    toggleHintBtn: document.getElementById("toggleHintBtn"),
    modalHint: document.getElementById("modalHint"),
    modalFlagForm: document.getElementById("modalFlagForm"),
    modalFlagInput: document.getElementById("modalFlagInput"),
    modalFlagResult: document.getElementById("modalFlagResult"),
    modalDownloadBtn: document.getElementById("modalDownloadBtn"),
    closeModalBtn: document.getElementById("closeModalBtn"),
    modalCloseFooterBtn: document.getElementById("modalCloseFooterBtn"),

    toast: document.getElementById("toast"),
  };

  /* ---------------- Theme ---------------- */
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

  /* ---------------- Storage ---------------- */
  function loadSolved() {
    try {
      const raw = localStorage.getItem(STORAGE_SOLVED);
      const parsed = raw ? JSON.parse(raw) : [];
      return new Set(Array.isArray(parsed) ? parsed.filter((n) => Number.isInteger(n)) : []);
    } catch {
      return new Set();
    }
  }

  function saveSolved() {
    try {
      localStorage.setItem(STORAGE_SOLVED, JSON.stringify([...solvedSet].sort((a, b) => a - b)));
    } catch {
      // Ignore storage quota errors
    }
  }

  function updateProgressUI() {
    const total = allLabs.length || 120;
    const count = solvedSet.size;
    const pct = Math.round((count / total) * 100);
    el.headerProgress.textContent = `${count} / ${total}`;
    el.progressPercent.textContent = `${pct}%`;
    el.progressFill.style.width = `${pct}%`;
    el.progressBarTrack.setAttribute("aria-valuenow", String(count));
    el.progressBarTrack.setAttribute("aria-valuemax", String(total));
    el.progressCountText.textContent = `${count} of ${total} labs solved`;
  }

  /* ---------------- Helpers ---------------- */
  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function formatBytes(bytes) {
    if (!Number.isFinite(bytes)) return "";
    if (bytes < 1024) return `${bytes} B`;
    return `${(bytes / 1024).toFixed(1)} KB`;
  }

  function difficultyClass(diff) {
    const d = (diff || "").toLowerCase();
    if (d.includes("advanced")) return "badge-advanced";
    if (d.includes("intermediate")) return "badge-mid";
    return "badge-beginner";
  }

  function styleIcon(style) {
    switch (style) {
      case "fs": return "bx-folder";
      case "crypto_fs": return "bx-lock-open-alt";
      case "port": return "bx-radio-circle-marked";
      case "nmap": return "bx-radar";
      case "recon_web": return "bx-globe";
      case "webapp": return "bx-window-alt";
      default: return "bx-terminal";
    }
  }

  function formatSimpleMarkdown(text) {
    // Only allow safe inline code + bold after escaping HTML
    return escapeHtml(text)
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*(.+?)\*/g, "<em>$1</em>");
  }

  function showToast(msg) {
    clearTimeout(toastTimer);
    el.toast.innerHTML = `<i class="bx bx-check-circle"></i><span>${escapeHtml(msg)}</span>`;
    el.toast.hidden = false;
    toastTimer = setTimeout(() => { el.toast.hidden = true; }, 2400);
  }

  async function sha256Hex(str) {
    if (!window.crypto || !window.crypto.subtle) {
      throw new Error("Web Crypto API unavailable. Open this page via https:// or localhost.");
    }
    const data = new TextEncoder().encode(str);
    const buf = await window.crypto.subtle.digest("SHA-256", data);
    return Array.from(new Uint8Array(buf))
      .map((b) => b.toString(16).padStart(2, "0"))
      .join("");
  }

  function renderResult(target, type, icon, message) {
    target.className = `flag-result ${type}`;
    target.innerHTML = `<i class="bx ${icon}"></i><span>${escapeHtml(message)}</span>`;
    target.hidden = false;
  }

  /* ---------------- Flag Verification ---------------- */
  async function verifyFlag(labId, rawFlag, resultEl) {
    const lab = allLabs.find((l) => l.id === Number(labId));
    if (!lab) {
      renderResult(resultEl, "warn", "bx-error-circle", "Please select a valid lab first.");
      return;
    }

    const candidate = (rawFlag || "").trim();
    if (!candidate) {
      renderResult(resultEl, "warn", "bx-info-circle", "Enter a flag in the format FLAG{...}.");
      return;
    }
    if (!/^FLAG\{[^}]+\}$/.test(candidate)) {
      renderResult(resultEl, "warn", "bx-error-circle", "Flag format should look like FLAG{...} (case-sensitive).");
      return;
    }
    if (!lab.flagHash) {
      renderResult(resultEl, "error", "bx-x-circle", `Hash unavailable for Lab ${lab.id}.`);
      return;
    }

    try {
      const digest = await sha256Hex(candidate);
      if (digest === lab.flagHash) {
        solvedSet.add(lab.id);
        saveSolved();
        updateProgressUI();
        refreshLabSelectLabels();
        renderLabs();
        if (activeModalLab && activeModalLab.id === lab.id) {
          renderModalBadges(lab);
        }
        renderResult(resultEl, "success", "bx-check-circle", `Correct! Lab ${lab.id} (${lab.title}) marked as solved.`);
        showToast(`Lab ${lab.id} solved!`);
      } else {
        renderResult(resultEl, "error", "bx-x-circle", `Incorrect flag for Lab ${lab.id}. Double-check spelling, case, and braces.`);
      }
    } catch (err) {
      renderResult(resultEl, "warn", "bx-error", err.message);
    }
  }

  /* ---------------- Populate Controls ---------------- */
  function populateModules() {
    const map = new Map();
    for (const lab of allLabs) {
      if (!map.has(lab.moduleNum)) map.set(lab.moduleNum, lab.module);
    }
    const sorted = [...map.entries()].sort((a, b) => a[0].localeCompare(b[0]));
    el.moduleFilter.innerHTML = `<option value="">All Modules (${sorted.length})</option>` +
      sorted.map(([num, label]) => `<option value="${escapeHtml(num)}">${escapeHtml(label)}</option>`).join("");
  }

  function refreshLabSelectLabels() {
    const prev = el.labSelect.value;
    el.labSelect.innerHTML = allLabs
      .map((lab) => {
        const mark = solvedSet.has(lab.id) ? "✓ " : "";
        return `<option value="${lab.id}">${mark}Lab ${lab.id} — ${escapeHtml(lab.title)}</option>`;
      })
      .join("");
    if (prev && allLabs.some((l) => String(l.id) === prev)) {
      el.labSelect.value = prev;
    }
  }

  /* ---------------- Filtering & Rendering ---------------- */
  function getFilteredLabs() {
    const q = el.searchInput.value.trim().toLowerCase();
    const mod = el.moduleFilter.value;
    const diff = el.difficultyFilter.value;
    const style = el.styleFilter.value;
    const status = el.statusFilter.value;

    return allLabs.filter((lab) => {
      if (mod && lab.moduleNum !== mod) return false;
      if (diff && lab.difficulty !== diff) return false;
      if (style && lab.style !== style) return false;
      if (status === "solved" && !solvedSet.has(lab.id)) return false;
      if (status === "unsolved" && solvedSet.has(lab.id)) return false;
      if (q) {
        const hay = `${lab.id} lab${lab.id} lab ${lab.id} ${lab.title} ${lab.module} ${lab.style} ${lab.difficulty}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }

  function renderLabs() {
    const items = getFilteredLabs();
    el.resultsCount.textContent = `Showing ${items.length} / ${allLabs.length}`;

    if (items.length === 0) {
      el.labsGrid.innerHTML = `
        <div class="empty-state">
          <i class="bx bx-search-alt"></i>
          <strong>No matching labs found</strong>
          <span>Try clearing your search or adjusting filters.</span>
        </div>`;
      return;
    }

    el.labsGrid.innerHTML = items.map((lab) => {
      const isSolved = solvedSet.has(lab.id);
      const idPad = String(lab.id).padStart(3, "0");
      return `
        <article class="lab-card glass ${isSolved ? "solved" : ""}" data-lab-id="${lab.id}">
          <div class="lab-card-top">
            <span class="lab-id">LAB ${idPad}</span>
            <div style="display:flex;gap:0.35rem;flex-wrap:wrap;align-items:center;">
              <span class="badge ${difficultyClass(lab.difficulty)}">${escapeHtml(lab.difficulty)}</span>
              ${isSolved ? '<span class="badge badge-solved"><i class="bx bx-check"></i> Solved</span>' : ""}
            </div>
          </div>

          <div>
            <h3 class="lab-title">${escapeHtml(lab.title)}</h3>
            <p class="lab-module">Module ${escapeHtml(lab.module)}</p>
          </div>

          <div class="lab-meta">
            <span class="badge badge-style"><i class="bx ${styleIcon(lab.style)}"></i> ${escapeHtml(lab.style)}</span>
            <span title="Files inside archive"><i class="bx bx-file"></i> ${lab.fileCount} files</span>
            <span title="ZIP archive size"><i class="bx bx-archive"></i> ${formatBytes(lab.zipSize)}</span>
          </div>

          <div class="lab-actions">
            <a class="btn btn-sm btn-primary" href="${escapeHtml(lab.download)}" download="${escapeHtml(lab.folder)}.zip" title="Download ${escapeHtml(lab.folder)} folder as ZIP">
              <i class="bx bx-download"></i>
              ${escapeHtml(lab.folder)}.zip
            </a>
            <button type="button" class="btn btn-sm btn-secondary js-check-flag" data-id="${lab.id}" title="Check flag for Lab ${lab.id}">
              <i class="bx bx-flag"></i>
            </button>
            <button type="button" class="btn btn-sm btn-ghost js-open-details" data-id="${lab.id}" title="View setup &amp; hint for Lab ${lab.id}">
              <i class="bx bx-info-circle"></i>
            </button>
          </div>
        </article>`;
    }).join("");
  }

  /* ---------------- Modal ---------------- */
  function renderModalBadges(lab) {
    const isSolved = solvedSet.has(lab.id);
    el.modalBadges.innerHTML = `
      <span class="lab-id">LAB ${String(lab.id).padStart(3, "0")}</span>
      <span class="badge ${difficultyClass(lab.difficulty)}">${escapeHtml(lab.difficulty)}</span>
      <span class="badge badge-style"><i class="bx ${styleIcon(lab.style)}"></i> ${escapeHtml(lab.style)}</span>
      ${isSolved ? '<span class="badge badge-solved"><i class="bx bx-check"></i> Solved</span>' : ""}
    `;
  }

  function openModal(labId) {
    const lab = allLabs.find((l) => l.id === Number(labId));
    if (!lab) return;
    activeModalLab = lab;

    renderModalBadges(lab);
    el.modalTitle.textContent = lab.title;
    el.modalModule.textContent = `Module ${lab.module}`;
    el.modalCommand.textContent = lab.command;
    el.modalSetupList.innerHTML = (lab.setup || [])
      .map((line) => `<li>${formatSimpleMarkdown(line.replace(/^\d+\.\s*/, ""))}</li>`)
      .join("");
    el.modalHint.textContent = lab.hint || "No hint available for this lab.";
    el.modalHint.hidden = true;
    el.toggleHintBtn.textContent = "Show Hint";
    el.modalFlagInput.value = "";
    el.modalFlagResult.hidden = true;
    el.modalDownloadBtn.href = lab.download;
    el.modalDownloadBtn.setAttribute("download", `${lab.folder}.zip`);
    el.modalDownloadBtn.innerHTML = `<i class="bx bx-download"></i> Download ${escapeHtml(lab.folder)}.zip (${formatBytes(lab.zipSize)})`;

    el.modal.hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeModal() {
    el.modal.hidden = true;
    document.body.style.overflow = "";
    activeModalLab = null;
  }

  /* ---------------- Events ---------------- */
  function bindEvents() {
    el.flagForm.addEventListener("submit", (e) => {
      e.preventDefault();
      verifyFlag(el.labSelect.value, el.flagInput.value, el.flagResult);
    });

    el.resetProgressBtn.addEventListener("click", () => {
      if (solvedSet.size === 0) return;
      if (!window.confirm("Reset all saved lab progress in this browser?")) return;
      solvedSet.clear();
      saveSolved();
      updateProgressUI();
      refreshLabSelectLabels();
      renderLabs();
      el.flagResult.hidden = true;
      showToast("Progress reset.");
    });

    [el.searchInput, el.moduleFilter, el.difficultyFilter, el.styleFilter, el.statusFilter].forEach((input) => {
      input.addEventListener("input", renderLabs);
      input.addEventListener("change", renderLabs);
    });

    el.clearFiltersBtn.addEventListener("click", () => {
      el.searchInput.value = "";
      el.moduleFilter.value = "";
      el.difficultyFilter.value = "";
      el.styleFilter.value = "";
      el.statusFilter.value = "";
      renderLabs();
    });

    el.labsGrid.addEventListener("click", (e) => {
      const checkBtn = e.target.closest(".js-check-flag");
      if (checkBtn) {
        const id = checkBtn.dataset.id;
        el.labSelect.value = id;
        el.flagResult.hidden = true;
        document.getElementById("checker").scrollIntoView({ behavior: "smooth", block: "center" });
        setTimeout(() => el.flagInput.focus(), 320);
        return;
      }
      const detailsBtn = e.target.closest(".js-open-details");
      if (detailsBtn) {
        openModal(detailsBtn.dataset.id);
      }
    });

    el.closeModalBtn.addEventListener("click", closeModal);
    el.modalCloseFooterBtn.addEventListener("click", closeModal);
    el.modal.addEventListener("click", (e) => {
      if (e.target === el.modal) closeModal();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !el.modal.hidden) closeModal();
    });

    el.toggleHintBtn.addEventListener("click", () => {
      const isHidden = el.modalHint.hidden;
      el.modalHint.hidden = !isHidden;
      el.toggleHintBtn.textContent = isHidden ? "Hide Hint" : "Show Hint";
    });

    el.copyCommandBtn.addEventListener("click", async () => {
      if (!activeModalLab) return;
      try {
        await navigator.clipboard.writeText(activeModalLab.command);
        showToast("Command copied to clipboard!");
      } catch {
        showToast("Copy failed — select and copy manually.");
      }
    });

    el.modalFlagForm.addEventListener("submit", (e) => {
      e.preventDefault();
      if (!activeModalLab) return;
      verifyFlag(activeModalLab.id, el.modalFlagInput.value, el.modalFlagResult);
    });
  }

  /* ---------------- Boot ---------------- */
  async function init() {
    initTheme();
    bindEvents();

    try {
      const res = await fetch("data/labs.json?v=20270101b", { cache: "no-store" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const payload = await res.json();
      allLabs = Array.isArray(payload.labs) ? payload.labs : [];

      populateModules();
      refreshLabSelectLabels();
      updateProgressUI();
      renderLabs();
    } catch (err) {
      el.labsGrid.innerHTML = `
        <div class="empty-state">
          <i class="bx bx-error-circle"></i>
          <strong>Could not load lab catalog</strong>
          <span>${escapeHtml(err.message)}. Serve this folder over HTTP or open on GitHub Pages.</span>
        </div>`;
      el.labSelect.innerHTML = `<option value="">Unavailable</option>`;
    }
  }

  init();
})();

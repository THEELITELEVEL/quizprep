/**
 * Telecom Quiz Master — Main Application Logic
 * Covers Dashboard, Interactive Study Booklet with Active Recall Blur,
 * SM-2 Spaced Repetition Flashcards, Quiz/Mock/Rapid-Fire Engine,
 * High-Yield Memory Drills, Instant Search, and HTTP/localStorage Persistence.
 */
(function () {
  'use strict';

  const STORAGE_KEY = 'telecom_quiz_master_v1';
  const DAY_MS = 24 * 60 * 60 * 1000;

  const state = {
    data: {
      kb: null,
      questions: [],
      flashcards: [],
    },
    progress: defaultProgress(),
    isHttp: location.protocol === 'http:' || location.protocol === 'https:',
    serverAvailable: false,
    saveTimer: null,

    currentView: 'dashboard',
    study: {
      selectedDomainId: 1, // 1..12 or 'appendices'
      activeTab: 'notes',  // 'notes' | 'terms' | 'revision'
      blurEnabled: false,
    },
    flashcards: {
      domainFilter: 'all',
      typeFilter: 'all',
      dueOnly: true,
      queue: [],
      sessionIndex: 0,
      flipped: false,
      showHint: false,
      reviewedInSession: 0,
    },
    quiz: {
      active: false,
      mode: 'standard',
      domain: 'all',
      count: 20,
      gen: 'mixed',
      questions: [],
      currentIndex: 0,
      answers: [], // { selectedIndex, isCorrect, timedOut }
      timerId: null,
      secondsLeft: 0,
      startedAt: 0,
      questionStartedAt: 0,
    },
    drills: {
      activeDrill: 'abbreviations',
      abbrCoverMode: 'hide_expansions', // 'hide_abbr' | 'hide_expansions' | 'show_all'
      abbrFilter: '',
      abbrStatusFilter: 'all', // 'all' | 'unmastered' | 'mastered'
      helplineScenario: null,
      helplineScore: { correct: 0, total: 0 },
      timelineMode: 'year', // 'year' | 'order'
      timelineFilterDomain: 'all',
      timelineQuiz: null,
      timelineScore: { correct: 0, total: 0 },
    },
    search: {
      query: '',
      debounceId: null,
    },
  };

  /* ========================================================================
   * 1. UTILITIES & HELPERS
   * ====================================================================== */

  function defaultProgress() {
    return {
      srs: {},
      quiz_history: [],
      masked_domains: {},
      streak: { count: 0, last_date: null },
      total_xp: 0,
    };
  }

  function $(id) {
    return document.getElementById(id);
  }

  function escapeHtml(value) {
    if (value === null || value === undefined) return '';
    return String(value)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function escapeRegExp(str) {
    return String(str).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  function highlightMatch(text, query) {
    const raw = String(text || '');
    const q = (query || '').trim();
    if (!q) return escapeHtml(raw);
    const terms = q.split(/\s+/).filter(Boolean).map(escapeRegExp);
    if (!terms.length) return escapeHtml(raw);
    const regex = new RegExp(`(${terms.join('|')})`, 'gi');
    let out = '';
    let lastIdx = 0;
    let match;
    while ((match = regex.exec(raw)) !== null) {
      if (match.index > lastIdx) {
        out += escapeHtml(raw.slice(lastIdx, match.index));
      }
      out += `<mark>${escapeHtml(match[0])}</mark>`;
      lastIdx = match.index + match[0].length;
      if (match[0].length === 0) regex.lastIndex++;
    }
    if (lastIdx < raw.length) {
      out += escapeHtml(raw.slice(lastIdx));
    }
    return out;
  }

  function shuffle(arr) {
    const copy = arr.slice();
    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      const tmp = copy[i];
      copy[i] = copy[j];
      copy[j] = tmp;
    }
    return copy;
  }

  function getLocalDateKey(dateObj) {
    const d = dateObj || new Date();
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${y}-${m}-${day}`;
  }

  function getTodayKey() {
    return getLocalDateKey(new Date());
  }

  function getYesterdayKey() {
    return getLocalDateKey(new Date(Date.now() - DAY_MS));
  }

  function getEffectiveStreak() {
    const s = state.progress.streak || { count: 0, last_date: null };
    if (!s.last_date || !s.count) return 0;
    const today = getTodayKey();
    const yesterday = getYesterdayKey();
    if (s.last_date === today || s.last_date === yesterday) {
      return Number(s.count) || 0;
    }
    return 0;
  }

  function formatDuration(seconds) {
    const s = Math.max(0, Math.floor(seconds || 0));
    const mins = Math.floor(s / 60);
    const secs = s % 60;
    return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
  }

  function formatInterval(days, isAgain) {
    if (isAgain) return '1 min';
    if (days < 1) {
      const hrs = Math.max(1, Math.round(days * 24));
      return `${hrs} hr`;
    }
    if (days === 1) return '1 day';
    if (days < 30) return `${days} days`;
    const months = (days / 30).toFixed(1).replace(/\.0$/, '');
    return `${months} mo`;
  }

  function getDomainMeta(domainId) {
    const idNum = Number(domainId);
    if (idNum === 0) {
      return { id: 0, code: '00', title: 'Competition Structure & Rules' };
    }
    if (idNum === 13) {
      return { id: 13, code: 'AB', title: 'Appendices A & B (Codes, Portals & Abbreviations)' };
    }
    const found = (state.data.kb?.domains || []).find((d) => Number(d.id) === idNum);
    if (found) return found;
    return { id: idNum, code: String(idNum).padStart(2, '0'), title: `Domain ${idNum}` };
  }

  function getDomainLabel(domainId) {
    const meta = getDomainMeta(domainId);
    if (meta.id === 0) return 'Competition Overview';
    if (meta.id === 13) return 'Appendix A & B';
    return `Domain ${meta.code}: ${meta.title}`;
  }

  /* ========================================================================
   * 2. DATA LOADING
   * ====================================================================== */

  async function loadDatasets() {
    if (window.__TELECOM_QUIZ_DATA__) {
      const d = window.__TELECOM_QUIZ_DATA__;
      state.data.kb = d.knowledge_base || null;
      state.data.questions = Array.isArray(d.questions) ? d.questions : [];
      state.data.flashcards = Array.isArray(d.flashcards) ? d.flashcards : [];
      return;
    }

    const paths = [
      ['/data/knowledge_base.json', '/data/questions.json', '/data/flashcards.json'],
      ['../data/knowledge_base.json', '../data/questions.json', '../data/flashcards.json'],
    ];

    for (const triple of paths) {
      try {
        const [kbRes, qRes, fcRes] = await Promise.all(triple.map((p) => fetch(p)));
        if (kbRes.ok && qRes.ok && fcRes.ok) {
          state.data.kb = await kbRes.json();
          state.data.questions = await qRes.json();
          state.data.flashcards = await fcRes.json();
          return;
        }
      } catch (_) {
        // Try next path
      }
    }
    throw new Error('Unable to load Telecom Quiz Master datasets.');
  }

  /* ========================================================================
   * 3. PERSISTENCE & STREAK
   * ====================================================================== */

  function normalizeProgress(raw) {
    const base = defaultProgress();
    if (!raw || typeof raw !== 'object') return base;
    base.srs = raw.srs && typeof raw.srs === 'object' ? raw.srs : {};
    base.quiz_history = Array.isArray(raw.quiz_history) ? raw.quiz_history : [];
    base.masked_domains = raw.masked_domains && typeof raw.masked_domains === 'object' ? raw.masked_domains : {};
    if (raw.streak && typeof raw.streak === 'object') {
      base.streak = {
        count: Number(raw.streak.count) || 0,
        last_date: raw.streak.last_date || null,
      };
    }
    base.total_xp = Number(raw.total_xp) || 0;
    return base;
  }

  function setSyncStatus(text, isOnline) {
    const el = $('syncStatus');
    if (!el) return;
    el.textContent = text;
    el.classList.toggle('online', Boolean(isOnline));
    el.classList.toggle('offline', !isOnline);
  }

  function saveLocalMirror() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state.progress));
    } catch (_) {
      // Ignore storage quota errors
    }
  }

  function loadLocalMirror() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) return normalizeProgress(JSON.parse(raw));
    } catch (_) {
      // Ignore parse errors
    }
    return defaultProgress();
  }

  async function loadProgress() {
    const localData = loadLocalMirror();

    if (state.isHttp) {
      try {
        const res = await fetch('/api/progress', { cache: 'no-store' });
        if (res.ok) {
          const serverData = normalizeProgress(await res.json());
          state.serverAvailable = true;
          const serverHasData =
            Object.keys(serverData.srs).length > 0 ||
            serverData.quiz_history.length > 0 ||
            serverData.total_xp > 0;
          const localHasData =
            Object.keys(localData.srs).length > 0 ||
            localData.quiz_history.length > 0 ||
            localData.total_xp > 0;

          if (!serverHasData && localHasData) {
            state.progress = localData;
            await persistToServer();
          } else {
            state.progress = serverData;
            saveLocalMirror();
          }
          setSyncStatus('Synced with local server', true);
          return;
        }
      } catch (_) {
        // Fall back to localStorage
      }
    }

    state.serverAvailable = false;
    state.progress = localData;
    setSyncStatus('Local storage active (offline)', false);
  }

  async function persistToServer() {
    if (!state.isHttp) return false;
    try {
      const res = await fetch('/api/progress', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(state.progress),
      });
      if (res.ok) {
        state.serverAvailable = true;
        const now = new Date();
        const hh = String(now.getHours()).padStart(2, '0');
        const mm = String(now.getMinutes()).padStart(2, '0');
        setSyncStatus(`Synced • ${hh}:${mm}`, true);
        return true;
      }
    } catch (_) {
      // Offline fallback
    }
    state.serverAvailable = false;
    setSyncStatus('Local storage active (offline)', false);
    return false;
  }

  function saveProgress(immediate) {
    saveLocalMirror();
    if (!state.isHttp) {
      setSyncStatus('Local storage active (offline)', false);
      return;
    }
    if (immediate) {
      if (state.saveTimer) {
        clearTimeout(state.saveTimer);
        state.saveTimer = null;
      }
      persistToServer();
      return;
    }
    if (state.saveTimer) clearTimeout(state.saveTimer);
    state.saveTimer = setTimeout(() => {
      state.saveTimer = null;
      persistToServer();
    }, 180);
  }

  async function resetProgress() {
    const ok = window.confirm(
      'Reset all flashcard reviews, quiz history, streak, and XP? This cannot be undone.'
    );
    if (!ok) return;

    state.progress = defaultProgress();
    saveLocalMirror();

    if (state.isHttp) {
      try {
        const res = await fetch('/api/progress/reset', { method: 'POST' });
        if (res.ok) {
          setSyncStatus('Progress reset & synced', true);
        } else {
          setSyncStatus('Local storage reset (offline)', false);
        }
      } catch (_) {
        setSyncStatus('Local storage reset (offline)', false);
      }
    } else {
      setSyncStatus('Progress reset (local storage)', false);
    }

    rebuildFlashcardQueue();
    updateStatsUI();
    renderCurrentView();
  }

  function touchStreak() {
    const today = getTodayKey();
    const yesterday = getYesterdayKey();
    const streak = state.progress.streak || { count: 0, last_date: null };
    if (streak.last_date === today) {
      if (!streak.count) streak.count = 1;
    } else if (streak.last_date === yesterday) {
      streak.count = (Number(streak.count) || 0) + 1;
      streak.last_date = today;
    } else {
      streak.count = 1;
      streak.last_date = today;
    }
    state.progress.streak = streak;
  }

  function awardXp(amount) {
    const val = Math.max(0, Math.round(amount || 0));
    state.progress.total_xp = (Number(state.progress.total_xp) || 0) + val;
  }

  /* ========================================================================
   * 4. MASTERY & STATS CALCULATIONS
   * ====================================================================== */

  function isCardMastered(record) {
    return Boolean(record && record.reps >= 1 && record.interval >= 3);
  }

  function isCardDue(card, nowMs) {
    const rec = state.progress.srs[card.id];
    if (!rec) return true;
    return Number(rec.due || 0) <= nowMs;
  }

  function computeDomainStats(domainId) {
    const cards = state.data.flashcards.filter((c) => Number(c.domain) === Number(domainId));
    const total = cards.length;
    if (!total) return { total: 0, reviewed: 0, mastered: 0, due: 0, masteryPct: 0 };

    const now = Date.now();
    let reviewed = 0;
    let mastered = 0;
    let due = 0;
    let weighted = 0;

    for (const c of cards) {
      const rec = state.progress.srs[c.id];
      if (!rec) {
        due++;
        continue;
      }
      if (rec.due <= now) due++;
      if (rec.reps >= 1) {
        reviewed++;
        if (rec.interval >= 3) {
          mastered++;
          weighted += 1;
        } else {
          weighted += 0.5;
        }
      } else if (rec.lapses > 0) {
        reviewed++;
      }
    }

    return {
      total,
      reviewed,
      mastered,
      due,
      masteryPct: Math.round((weighted / total) * 100),
    };
  }

  function computeGlobalStats() {
    const cards = state.data.flashcards;
    const totalCards = cards.length;
    const now = Date.now();
    let reviewed = 0;
    let due = 0;
    let weighted = 0;

    for (const c of cards) {
      const rec = state.progress.srs[c.id];
      if (!rec) {
        due++;
        continue;
      }
      if (rec.due <= now) due++;
      if (rec.reps >= 1) {
        reviewed++;
        weighted += rec.interval >= 3 ? 1 : 0.5;
      } else if (rec.lapses > 0) {
        reviewed++;
      }
    }

    const masteryPct = totalCards ? Math.round((weighted / totalCards) * 100) : 0;

    const history = state.progress.quiz_history || [];
    let totalQ = 0;
    let totalCorrect = 0;
    for (const h of history) {
      totalQ += Number(h.total) || 0;
      totalCorrect += Number(h.correct) || 0;
    }
    const accuracyPct = totalQ ? Math.round((totalCorrect / totalQ) * 100) : null;

    return {
      totalCards,
      reviewed,
      due,
      masteryPct,
      quizzesTaken: history.length,
      accuracyPct,
      streakDays: getEffectiveStreak(),
      totalXp: Number(state.progress.total_xp) || 0,
    };
  }

  function updateStatsUI() {
    const s = computeGlobalStats();
    const streakLabel = `${s.streakDays} ${s.streakDays === 1 ? 'day' : 'days'}`;

    if ($('sidebarStreak')) $('sidebarStreak').textContent = streakLabel;
    if ($('sidebarMastered')) $('sidebarMastered').textContent = `${s.masteryPct}%`;
    if ($('sidebarXp')) $('sidebarXp').textContent = String(s.totalXp);
    if ($('dueBadge')) $('dueBadge').textContent = String(s.due);

    if ($('heroDueCount')) $('heroDueCount').textContent = String(s.due);
    if ($('kpiMastery')) $('kpiMastery').textContent = `${s.masteryPct}%`;
    if ($('kpiCardsReviewed')) {
      $('kpiCardsReviewed').textContent = `${s.reviewed} / ${s.totalCards} flashcards reviewed`;
    }
    if ($('kpiDue')) $('kpiDue').textContent = String(s.due);
    if ($('kpiAccuracy')) {
      $('kpiAccuracy').textContent = s.accuracyPct === null ? '—' : `${s.accuracyPct}%`;
    }
    if ($('kpiQuizzesTaken')) {
      $('kpiQuizzesTaken').textContent = `${s.quizzesTaken} ${
        s.quizzesTaken === 1 ? 'quiz' : 'quizzes'
      } completed`;
    }
    if ($('kpiStreak')) $('kpiStreak').textContent = streakLabel;
    if ($('kpiXp')) $('kpiXp').textContent = `${s.totalXp} Total XP`;
  }

  /* ========================================================================
   * 5. NAVIGATION
   * ====================================================================== */

  function switchView(viewName) {
    const valid = ['dashboard', 'study', 'flashcards', 'quiz', 'drills', 'search'];
    if (!valid.includes(viewName)) return;

    if (state.currentView === 'quiz' && viewName !== 'quiz' && state.quiz.active && state.quiz.timerId) {
      clearInterval(state.quiz.timerId);
      state.quiz.timerId = null;
    }

    state.currentView = viewName;

    document.querySelectorAll('#navList .nav-btn').forEach((btn) => {
      btn.classList.toggle('active', btn.dataset.view === viewName);
    });
    document.querySelectorAll('main .view').forEach((sec) => {
      sec.classList.toggle('active', sec.id === `view-${viewName}`);
    });

    renderCurrentView();

    if (viewName === 'quiz' && state.quiz.active && !state.quiz.timerId) {
      if ((state.quiz.mode === 'mock' || state.quiz.mode === 'rapid') && state.quiz.secondsLeft > 0) {
        startQuizTimer();
      }
    }
  }

  function renderCurrentView() {
    updateStatsUI();
    switch (state.currentView) {
      case 'dashboard':
        renderDashboard();
        break;
      case 'study':
        renderStudyView();
        break;
      case 'flashcards':
        renderFlashcardView();
        break;
      case 'quiz':
        if (!state.quiz.active && $('quizResultPanel').classList.contains('hidden')) {
          $('quizSetupPanel').classList.remove('hidden');
          $('quizActivePanel').classList.add('hidden');
        }
        break;
      case 'drills':
        renderDrillsView();
        break;
      case 'search':
        renderSearchResults(state.search.query);
        break;
    }
  }

  /* ========================================================================
   * 6. DASHBOARD
   * ====================================================================== */

  function renderDashboard() {
    updateStatsUI();

    const domains = state.data.kb?.domains || [];
    const grid = $('dashboardDomainGrid');
    if (grid) {
      grid.innerHTML = domains
        .map((d) => {
          const stats = computeDomainStats(d.id);
          const qCount = state.data.questions.filter((q) => Number(q.domain) === Number(d.id)).length;
          return `
            <article class="domain-card" data-domain-id="${d.id}">
              <div class="domain-card-top">
                <span class="domain-code">Domain ${escapeHtml(d.code)}</span>
                <span class="domain-pages">pp. ${escapeHtml(d.pages)} • ${qCount} MCQs</span>
              </div>
              <h3 class="domain-card-title">${escapeHtml(d.title)}</h3>
              <p class="domain-card-tagline">${escapeHtml(d.tagline)}</p>
              <div class="progress-wrap">
                <div class="progress-row">
                  <span>${stats.due} due / ${stats.total} cards</span>
                  <span>${stats.masteryPct}%</span>
                </div>
                <div class="progress-bar">
                  <div class="progress-fill" style="width:${stats.masteryPct}%"></div>
                </div>
              </div>
              <div class="domain-card-actions">
                <button class="btn-secondary btn-sm" type="button" onclick="app.openDomainStudy(${d.id})">Study</button>
                <button class="btn-ghost btn-sm" type="button" onclick="app.startDomainFlashcards(${d.id})">Cards</button>
                <button class="btn-ghost btn-sm" type="button" onclick="app.startDomainQuiz(${d.id})">Quiz</button>
              </div>
            </article>
          `;
        })
        .join('');
    }

    const roundsEl = $('competitionRoundsList');
    if (roundsEl) {
      const rounds = state.data.kb?.meta?.competition_rounds || [];
      roundsEl.innerHTML = rounds
        .map(
          (r) => `
            <div class="round-item">
              <div>
                <strong>${escapeHtml(r.level)}</strong>
                <div class="muted">${escapeHtml(r.details)}</div>
              </div>
              <span class="round-badge">${escapeHtml(r.round)}</span>
            </div>
          `
        )
        .join('');
    }

    const recentEl = $('recentQuizzesList');
    if (recentEl) {
      const history = (state.progress.quiz_history || []).slice().reverse().slice(0, 6);
      if (!history.length) {
        recentEl.innerHTML =
          '<p class="muted">No quizzes taken yet. Try a Domain Drill or 25-Q Mock Quiz!</p>';
      } else {
        recentEl.innerHTML = history
          .map((h) => {
            const pct = h.total ? Math.round((h.correct / h.total) * 100) : 0;
            const modeLabel =
              h.mode === 'mock'
                ? 'Mock'
                : h.mode === 'rapid'
                ? 'Rapid Fire'
                : h.mode === 'tricky'
                ? 'Tricky'
                : 'Practice';
            const scopeLabel = h.domain === 'all' ? 'All Domains' : getDomainLabel(h.domain);
            const dateStr = h.timestamp
              ? new Date(h.timestamp).toLocaleDateString(undefined, {
                  month: 'short',
                  day: 'numeric',
                  hour: '2-digit',
                  minute: '2-digit',
                })
              : '';
            const pillClass = pct >= 75 ? 'high' : pct < 50 ? 'low' : '';
            return `
              <div class="quiz-history-item">
                <div>
                  <strong>${escapeHtml(modeLabel)} • ${escapeHtml(scopeLabel)}</strong>
                  <div class="muted">+${h.xp || 0} XP • ${formatDuration(h.durationSec)} • ${escapeHtml(dateStr)}</div>
                </div>
                <span class="score-pill ${pillClass}">${h.correct}/${h.total} (${pct}%)</span>
              </div>
            `;
          })
          .join('');
      }
    }
  }

  /* ========================================================================
   * 7. STUDY BOOKLET & ACTIVE RECALL BLUR
   * ====================================================================== */

  function buildBlurRegex(domain) {
    const terms = [];
    if (domain && Array.isArray(domain.key_terms)) {
      for (const kt of domain.key_terms) {
        if (kt.term) {
          for (const part of kt.term.split('/')) {
            const clean = part.trim();
            if (clean.length >= 2) terms.push(escapeRegExp(clean));
          }
        }
      }
    }
    const fixedPatterns = [
      '\\*#?\\d{2,4}#?',
      '\\b(?:\\d{1,2}\\s+)?(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\\s+(?:18|19|20)\\d{2}\\b',
      '\\b(?:18|19|20)\\d{2}(?:-\\d{2,4})?\\b',
      '\\b\\d+(?:\\.\\d+)?\\s*(?:%|crore|lakh|billion|million|Gbps|Mbps|kbps|MB\\/s|GHz|MHz|kHz|Hz|W\\/m²|W\\/kg|km|ms|bits?|bytes?|days?|years?|hours?|minutes?|digits?)\\b',
      '\\bSection\\s+\\d+[A-Za-z]*\\b',
      '₹\\s?\\d+(?:[.,]\\d+)?(?:\\s*(?:lakh|crore))?',
      '\\b(?:1930|1909|1900|14422|1963|1800-110-420|1098|112|140|66A|66C|66D|5Gi|5GC|5G\\s?NR)\\b',
    ];

    terms.sort((a, b) => b.length - a.length);
    const allPatterns = [...fixedPatterns, ...terms.map((t) => `\\b${t}\\b`)];
    return new RegExp(`(${allPatterns.join('|')})`, 'g');
  }

  function formatStudyText(text, blurRegex) {
    const raw = String(text || '');
    if (!state.study.blurEnabled || !blurRegex) {
      return escapeHtml(raw);
    }
    blurRegex.lastIndex = 0;
    let out = '';
    let lastIdx = 0;
    let match;
    while ((match = blurRegex.exec(raw)) !== null) {
      if (match.index > lastIdx) {
        out += escapeHtml(raw.slice(lastIdx, match.index));
      }
      out += `<span class="blur-mask" tabindex="0" role="button" title="Click to reveal/hide">${escapeHtml(
        match[0]
      )}</span>`;
      lastIdx = match.index + match[0].length;
      if (match[0].length === 0) blurRegex.lastIndex++;
    }
    if (lastIdx < raw.length) {
      out += escapeHtml(raw.slice(lastIdx));
    }
    return out;
  }

  function renderStudyView() {
    const domains = state.data.kb?.domains || [];
    const selector = $('studyDomainList');
    const reader = $('studyReader');
    const blurToggle = $('memoryBlurToggle');
    if (blurToggle) blurToggle.checked = state.study.blurEnabled;

    if (selector) {
      const domainItems = domains
        .map((d) => {
          const active = state.study.selectedDomainId === d.id;
          return `
            <button type="button" class="domain-sel-btn ${active ? 'active' : ''}" data-study-domain="${d.id}">
              <span class="domain-sel-num">${escapeHtml(d.code)}</span>
              <span>${escapeHtml(d.title)}</span>
            </button>
          `;
        })
        .join('');

      const appActive = state.study.selectedDomainId === 'appendices';
      const appendixItem = `
        <button type="button" class="domain-sel-btn ${appActive ? 'active' : ''}" data-study-domain="appendices">
          <span class="domain-sel-num">AB</span>
          <span>Appendices A & B Reference</span>
        </button>
      `;
      selector.innerHTML = domainItems + appendixItem;
    }

    if (!reader) return;
    reader.classList.toggle('blur-active', state.study.blurEnabled);

    if (state.study.selectedDomainId === 'appendices') {
      renderAppendicesReader(reader);
      return;
    }

    const domain = domains.find((d) => d.id === Number(state.study.selectedDomainId)) || domains[0];
    if (!domain) {
      reader.innerHTML = '<p class="muted">No domain content available.</p>';
      return;
    }

    const stats = computeDomainStats(domain.id);
    const blurRegex = state.study.blurEnabled ? buildBlurRegex(domain) : null;
    const calloutIcons = {
      did_you_know: '💡 Did You Know?',
      remember: '📌 Remember',
      stay_safe: '🛡️ Stay Safe',
    };

    let tabBody = '';
    if (state.study.activeTab === 'notes') {
      const goalsHtml = (domain.learning_goals || []).length
        ? `<div class="goals-box">
            <h3>What you will learn</h3>
            <ul>
              ${domain.learning_goals.map((g) => `<li>${escapeHtml(g)}</li>`).join('')}
            </ul>
          </div>`
        : '';

      const sectionsHtml = (domain.sections || [])
        .map(
          (sec) => `
            <div class="study-section">
              <h3>${escapeHtml(sec.heading)}</h3>
              <ul class="study-points">
                ${(sec.points || []).map((pt) => `<li>${formatStudyText(pt, blurRegex)}</li>`).join('')}
              </ul>
            </div>
          `
        )
        .join('');

      const calloutsHtml = (domain.callouts || []).length
        ? `<div class="callout-grid">
            ${domain.callouts
              .map((c) => {
                const type = escapeHtml(c.type || 'remember');
                const badge = calloutIcons[c.type] || '📌 Note';
                return `
                  <div class="callout ${type}">
                    <div class="callout-title">${badge} — ${escapeHtml(c.title)}</div>
                    <p>${formatStudyText(c.text, blurRegex)}</p>
                  </div>
                `;
              })
              .join('')}
          </div>`
        : '';

      tabBody = goalsHtml + sectionsHtml + calloutsHtml;
    } else if (state.study.activeTab === 'terms') {
      const terms = domain.key_terms || [];
      tabBody = `
        <table class="terms-table">
          <thead>
            <tr>
              <th>Key Term</th>
              <th>Meaning / Explanation</th>
            </tr>
          </thead>
          <tbody>
            ${terms
              .map(
                (t) => `
                  <tr>
                    <td class="term-name">${formatStudyText(t.term, blurRegex)}</td>
                    <td>${formatStudyText(t.meaning, blurRegex)}</td>
                  </tr>
                `
              )
              .join('')}
          </tbody>
        </table>
      `;
    } else {
      const rev = domain.quick_revision || [];
      tabBody = `
        <div class="quick-revision-box">
          <h3>High-Yield Quick Revision Points</h3>
          <ol class="revision-list">
            ${rev.map((pt) => `<li>${formatStudyText(pt, blurRegex)}</li>`).join('')}
          </ol>
        </div>
      `;
    }

    reader.innerHTML = `
      <div class="reader-header">
        <div>
          <span class="pill-badge">Domain ${escapeHtml(domain.code)} • Pages ${escapeHtml(domain.pages)} • ${stats.masteryPct}% Mastered</span>
          <h2 style="margin-top:8px;">${escapeHtml(domain.title)}</h2>
          <div class="hindi-title">${escapeHtml(domain.hindi_title || '')}</div>
          <p class="reader-tagline">${escapeHtml(domain.tagline || '')}</p>
        </div>
        <div class="header-actions">
          <button type="button" class="btn-primary btn-sm" onclick="app.startDomainFlashcards(${domain.id})">
            Drill Flashcards (${stats.total})
          </button>
          <button type="button" class="btn-amber btn-sm" onclick="app.startDomainQuiz(${domain.id})">
            Domain Quiz
          </button>
        </div>
      </div>

      <div class="tab-pills reader-subtabs">
        <button type="button" class="tab-pill ${state.study.activeTab === 'notes' ? 'active' : ''}" data-study-tab="notes">
          Notes & Callouts
        </button>
        <button type="button" class="tab-pill ${state.study.activeTab === 'terms' ? 'active' : ''}" data-study-tab="terms">
          Key Terms (${(domain.key_terms || []).length})
        </button>
        <button type="button" class="tab-pill ${state.study.activeTab === 'revision' ? 'active' : ''}" data-study-tab="revision">
          Quick Revision (${(domain.quick_revision || []).length})
        </button>
      </div>

      <div>${tabBody}</div>
    `;
  }

  function renderAppendicesReader(reader) {
    const kb = state.data.kb || {};
    const helplines = kb.helplines_and_codes || [];
    const portals = kb.portals || [];
    const abbrs = kb.abbreviations || [];
    const blurRegex = state.study.blurEnabled ? buildBlurRegex(null) : null;

    reader.innerHTML = `
      <div class="reader-header">
        <div>
          <span class="pill-badge">Appendices A & B • Pages 58–61</span>
          <h2 style="margin-top:8px;">Helplines, Short Codes, Portals & Abbreviations</h2>
          <div class="hindi-title">हेल्पलाइन, शॉर्ट कोड, पोर्टल और संक्षिप्ताक्षर</div>
          <p class="reader-tagline">Master all ${helplines.length} helplines/codes, ${portals.length} official portals, and ${abbrs.length} telecom abbreviations.</p>
        </div>
        <div class="header-actions">
          <button type="button" class="btn-primary btn-sm" onclick="app.startDomainFlashcards(13)">
            Appendix Flashcards
          </button>
          <button type="button" class="btn-amber btn-sm" onclick="app.openDrill('abbreviations')">
            Open Memory Drills
          </button>
        </div>
      </div>

      <div>
        <div class="study-section">
          <h3>Appendix A: Important Helplines & Short Codes (${helplines.length})</h3>
          <table class="terms-table">
            <thead>
              <tr><th>Code</th><th>Category</th><th>Purpose & Scenario</th></tr>
            </thead>
            <tbody>
              ${helplines
                .map(
                  (h) => `
                  <tr>
                    <td class="term-name">${formatStudyText(h.code, blurRegex)}</td>
                    <td><span class="pill-badge">${escapeHtml(h.category)}</span></td>
                    <td>${formatStudyText(h.purpose, blurRegex)}<div class="muted">${escapeHtml(h.scenario)}</div></td>
                  </tr>
                `
                )
                .join('')}
            </tbody>
          </table>
        </div>

        <div class="study-section">
          <h3>Appendix A: Official Portals & Apps (${portals.length})</h3>
          <table class="terms-table">
            <thead>
              <tr><th>Portal / App</th><th>Owner</th><th>Purpose</th></tr>
            </thead>
            <tbody>
              ${portals
                .map(
                  (p) => `
                  <tr>
                    <td class="term-name">${escapeHtml(p.portal)}</td>
                    <td><span class="pill-badge">${escapeHtml(p.owner)}</span></td>
                    <td>${formatStudyText(p.purpose, blurRegex)}</td>
                  </tr>
                `
                )
                .join('')}
            </tbody>
          </table>
        </div>

        <div class="study-section">
          <h3>Appendix B: Telecom Abbreviations (${abbrs.length})</h3>
          <p class="muted">Use the <a href="#" onclick="app.openDrill('abbreviations'); return false;">Abbreviations Memory Drill</a> for cover-one-column testing.</p>
          <table class="terms-table">
            <thead>
              <tr><th>Abbreviation</th><th>Full Form</th></tr>
            </thead>
            <tbody>
              ${abbrs
                .map(
                  (a) => `
                  <tr>
                    <td class="term-name">${formatStudyText(a.abbr, blurRegex)}</td>
                    <td>${formatStudyText(a.full, blurRegex)}</td>
                  </tr>
                `
                )
                .join('')}
            </tbody>
          </table>
        </div>
      </div>
    `;
  }

  /* ========================================================================
   * 8. SM-2 FLASHCARDS
   * ====================================================================== */

  function populateFilterDropdowns() {
    const domains = state.data.kb?.domains || [];
    const fcDomain = $('fcDomainFilter');
    if (fcDomain) {
      fcDomain.innerHTML = [
        '<option value="all">All Domains</option>',
        ...domains.map((d) => `<option value="${d.id}">Domain ${escapeHtml(d.code)}: ${escapeHtml(d.title)}</option>`),
        '<option value="13">Appendix A & B (Codes, Portals, Abbr)</option>',
      ].join('');
      fcDomain.value = String(state.flashcards.domainFilter);
    }

    const qDomain = $('quizDomainSelect');
    if (qDomain) {
      qDomain.innerHTML = [
        '<option value="all">All Domains (1–12 + Appendices)</option>',
        '<option value="0">Competition Structure & Rules</option>',
        ...domains.map((d) => `<option value="${d.id}">Domain ${escapeHtml(d.code)}: ${escapeHtml(d.title)}</option>`),
        '<option value="13">Appendix A & B (Codes, Portals, Abbr)</option>',
      ].join('');
    }
  }

  function computeSM2(prevRecord, quality, nowMs) {
    const rec = prevRecord || { easeFactor: 2.5, interval: 0, reps: 0, due: 0, lapses: 0 };
    let ef = Number(rec.easeFactor) || 2.5;
    let interval = Number(rec.interval) || 0;
    let reps = Number(rec.reps) || 0;
    let lapses = Number(rec.lapses) || 0;

    if (quality === 1) {
      reps = 0;
      interval = 0;
      lapses += 1;
      ef = Math.max(1.3, Number((ef - 0.2).toFixed(2)));
      return {
        easeFactor: ef,
        interval,
        reps,
        lapses,
        due: nowMs + 60 * 1000,
        previewLabel: formatInterval(0, true),
      };
    }

    if (quality === 3) {
      if (reps === 0) {
        interval = 0.5;
      } else {
        interval = Math.max(1, Math.round(interval * 1.2));
      }
      reps += 1;
      ef = Math.max(1.3, Number((ef - 0.15).toFixed(2)));
    } else if (quality === 4) {
      if (reps === 0) interval = 1;
      else if (reps === 1) interval = 6;
      else interval = Math.max(1, Math.round(interval * ef));
      reps += 1;
    } else {
      if (reps === 0) interval = 4;
      else if (reps === 1) interval = 8;
      else interval = Math.max(2, Math.round(interval * ef * 1.3));
      reps += 1;
      ef = Math.min(3.0, Number((ef + 0.1).toFixed(2)));
    }

    return {
      easeFactor: ef,
      interval,
      reps,
      lapses,
      due: nowMs + Math.round(interval * DAY_MS),
      previewLabel: formatInterval(interval, false),
    };
  }

  function rebuildFlashcardQueue() {
    const { domainFilter, typeFilter, dueOnly } = state.flashcards;
    const now = Date.now();
    const list = state.data.flashcards.filter((c) => {
      if (domainFilter !== 'all' && String(c.domain) !== String(domainFilter)) return false;
      if (typeFilter !== 'all' && c.type !== typeFilter) return false;
      if (dueOnly && !isCardDue(c, now)) return false;
      return true;
    });

    list.sort((a, b) => {
      const ra = state.progress.srs[a.id];
      const rb = state.progress.srs[b.id];
      if (ra && !rb) return -1;
      if (!ra && rb) return 1;
      if (ra && rb) return (ra.due || 0) - (rb.due || 0);
      return 0;
    });

    state.flashcards.queue = list;
    state.flashcards.sessionIndex = 0;
    state.flashcards.flipped = false;
    state.flashcards.showHint = false;
  }

  function renderFlashcardView() {
    if ($('fcDomainFilter')) $('fcDomainFilter').value = String(state.flashcards.domainFilter);
    if ($('fcTypeFilter')) $('fcTypeFilter').value = String(state.flashcards.typeFilter);
    if ($('fcDueOnlyToggle')) $('fcDueOnlyToggle').checked = Boolean(state.flashcards.dueOnly);

    const stage = $('flashcardStage');
    if (!stage) return;

    const queue = state.flashcards.queue;
    if (!queue.length) {
      stage.innerHTML = `
        <div class="fc-empty">
          <h3>All caught up!</h3>
          <p class="muted">No cards are currently due for the selected filters.</p>
          <div class="header-actions" style="justify-content:center; margin-top:14px;">
            <button type="button" class="btn-primary" id="fcShowAllBtn">Practice All Matching Cards</button>
            <button type="button" class="btn-amber" onclick="app.switchView('quiz')">Take a Quiz Instead</button>
          </div>
        </div>
      `;
      const showAllBtn = $('fcShowAllBtn');
      if (showAllBtn) {
        showAllBtn.addEventListener('click', () => {
          state.flashcards.dueOnly = false;
          rebuildFlashcardQueue();
          renderFlashcardView();
        });
      }
      return;
    }

    const idx = Math.min(state.flashcards.sessionIndex, queue.length - 1);
    state.flashcards.sessionIndex = idx;
    const card = queue[idx];
    const rec = state.progress.srs[card.id];
    const now = Date.now();

    const pAgain = computeSM2(rec, 1, now).previewLabel;
    const pHard = computeSM2(rec, 3, now).previewLabel;
    const pGood = computeSM2(rec, 4, now).previewLabel;
    const pEasy = computeSM2(rec, 5, now).previewLabel;

    const statusText = !rec ? 'New' : isCardMastered(rec) ? 'Mastered' : 'Learning';
    const pct = Math.round(((idx + 1) / queue.length) * 100);

    stage.innerHTML = `
      <div class="fc-topbar">
        <div class="fc-meta-pills">
          <span class="fc-tag">${escapeHtml(getDomainLabel(card.domain))}</span>
          <span class="fc-tag type">${escapeHtml(card.type)}</span>
          <span class="fc-tag">${statusText}</span>
        </div>
        <div class="muted">
          Card ${idx + 1} of ${queue.length} • Reviewed this session: ${state.flashcards.reviewedInSession}
        </div>
      </div>

      <div class="fc-progress-wrap">
        <div class="progress-bar">
          <div class="progress-fill" style="width:${pct}%"></div>
        </div>
      </div>

      <div class="flashcard-scene">
        <div class="flashcard ${state.flashcards.flipped ? 'flipped' : ''}" id="activeFlashcard" role="button" tabindex="0" aria-label="Flashcard — click or press Space to flip">
          <div class="flashcard-inner">
            <div class="flashcard-face flashcard-front">
              <div class="fc-face-label">Question / Prompt</div>
              <div class="fc-prompt">${escapeHtml(card.front)}</div>
              ${
                card.hint
                  ? `<div style="margin-top:14px;">
                      ${
                        state.flashcards.showHint
                          ? `<span class="fc-hint">Hint: ${escapeHtml(card.hint)}</span>`
                          : `<button type="button" class="btn-ghost btn-sm" id="fcHintBtn">Show Hint</button>`
                      }
                    </div>`
                  : ''
              }
              <div class="fc-tap-note">Click card or press Space to reveal answer</div>
            </div>
            <div class="flashcard-face flashcard-back">
              <div class="fc-face-label">Answer</div>
              <div class="fc-answer">${escapeHtml(card.back)}</div>
              ${card.hint ? `<div class="fc-hint">Source: ${escapeHtml(card.hint)}</div>` : ''}
            </div>
          </div>
        </div>
      </div>

      <div class="fc-controls">
        <div class="header-actions">
          <button type="button" class="btn-secondary" id="fcPrevBtn" ${idx === 0 ? 'disabled' : ''}>← Prev</button>
          <button type="button" class="btn-primary" id="fcFlipBtn">
            ${state.flashcards.flipped ? 'Show Front (Space)' : 'Flip Card (Space)'}
          </button>
          <button type="button" class="btn-secondary" id="fcSkipBtn" ${queue.length <= 1 ? 'disabled' : ''}>Skip →</button>
        </div>

        <div class="sm2-actions">
          <button type="button" class="sm2-btn sm2-again" data-grade="1" ${state.flashcards.flipped ? '' : 'disabled'}>
            <span class="sm2-label">Again</span>
            <span class="sm2-interval">${escapeHtml(pAgain)}</span>
            <span class="sm2-key">Key 1</span>
          </button>
          <button type="button" class="sm2-btn sm2-hard" data-grade="3" ${state.flashcards.flipped ? '' : 'disabled'}>
            <span class="sm2-label">Hard</span>
            <span class="sm2-interval">${escapeHtml(pHard)}</span>
            <span class="sm2-key">Key 2</span>
          </button>
          <button type="button" class="sm2-btn sm2-good" data-grade="4" ${state.flashcards.flipped ? '' : 'disabled'}>
            <span class="sm2-label">Good</span>
            <span class="sm2-interval">${escapeHtml(pGood)}</span>
            <span class="sm2-key">Key 3</span>
          </button>
          <button type="button" class="sm2-btn sm2-easy" data-grade="5" ${state.flashcards.flipped ? '' : 'disabled'}>
            <span class="sm2-label">Easy</span>
            <span class="sm2-interval">${escapeHtml(pEasy)}</span>
            <span class="sm2-key">Key 4</span>
          </button>
        </div>
      </div>
    `;
  }

  function flipCard() {
    if (!state.flashcards.queue.length) return;
    state.flashcards.flipped = !state.flashcards.flipped;
    renderFlashcardView();
  }

  function gradeCard(quality) {
    const queue = state.flashcards.queue;
    if (!queue.length) return;
    const idx = Math.min(state.flashcards.sessionIndex, queue.length - 1);
    const card = queue[idx];
    const now = Date.now();
    const next = computeSM2(state.progress.srs[card.id], quality, now);

    state.progress.srs[card.id] = {
      easeFactor: next.easeFactor,
      interval: next.interval,
      reps: next.reps,
      lapses: next.lapses,
      due: next.due,
    };

    const xpMap = { 1: 5, 3: 8, 4: 10, 5: 15 };
    awardXp(xpMap[quality] || 10);
    touchStreak();
    state.flashcards.reviewedInSession += 1;

    saveProgress(false);
    updateStatsUI();

    if (state.flashcards.dueOnly) {
      queue.splice(idx, 1);
      if (quality === 1) {
        const insertAt = Math.min(queue.length, idx + 3);
        queue.splice(insertAt, 0, card);
      }
      if (state.flashcards.sessionIndex >= queue.length) {
        state.flashcards.sessionIndex = 0;
      }
    } else {
      state.flashcards.sessionIndex = (idx + 1) % queue.length;
    }

    state.flashcards.flipped = false;
    state.flashcards.showHint = false;
    renderFlashcardView();
  }

  /* ========================================================================
   * 9. QUIZ & MOCK EXAM ENGINE
   * ====================================================================== */

  function pickDistinctDistractors(pool, correctValue, count) {
    const candidates = shuffle(
      pool.filter((v) => v && String(v).trim().toLowerCase() !== String(correctValue).trim().toLowerCase())
    );
    const out = [];
    const seen = new Set([String(correctValue).trim().toLowerCase()]);
    for (const c of candidates) {
      const key = String(c).trim().toLowerCase();
      if (!seen.has(key)) {
        seen.add(key);
        out.push(c);
        if (out.length >= count) break;
      }
    }
    return out;
  }

  function makeGeneratedMcq(id, domain, page, question, correctOption, distractorPool, explanation) {
    const distractors = pickDistinctDistractors(distractorPool, correctOption, 3);
    if (distractors.length < 3) return null;
    const rawOpts = [correctOption, ...distractors];
    const shuffled = shuffle(rawOpts.map((text, idx) => ({ text, isCorrect: idx === 0 })));
    return {
      id,
      domain,
      page,
      difficulty: 'generated',
      question,
      options: shuffled.map((o) => o.text),
      answerIndex: shuffled.findIndex((o) => o.isCorrect),
      explanation,
      isGenerated: true,
    };
  }

  function generateDynamicQuestions(domainFilter) {
    const kb = state.data.kb || {};
    const generated = [];
    const dFilter = String(domainFilter);

    // 1. Abbreviations (Appendix B — 141 items)
    if (dFilter === 'all' || dFilter === '13') {
      const abbrs = kb.abbreviations || [];
      const allFulls = abbrs.map((a) => a.full);
      const allShort = abbrs.map((a) => a.abbr);

      abbrs.forEach((item, idx) => {
        if (idx % 2 === 0) {
          const sameStartFulls = abbrs
            .filter((x) => x.abbr[0] === item.abbr[0] && x.abbr !== item.abbr)
            .map((x) => x.full);
          const pool = sameStartFulls.length >= 3 ? sameStartFulls : allFulls;
          const q = makeGeneratedMcq(
            `gen_abbr_f_${idx}`,
            13,
            '59-61',
            `In Indian telecom (Appendix B), what does "${item.abbr}" stand for?`,
            item.full,
            pool,
            `${item.abbr} stands for ${item.full}.`
          );
          if (q) generated.push(q);
        } else {
          const sameStartAbbrs = abbrs
            .filter((x) => x.abbr[0] === item.abbr[0] && x.abbr !== item.abbr)
            .map((x) => x.abbr);
          const pool = sameStartAbbrs.length >= 3 ? sameStartAbbrs : allShort;
          const q = makeGeneratedMcq(
            `gen_abbr_s_${idx}`,
            13,
            '59-61',
            `Which telecom abbreviation stands for "${item.full}"?`,
            item.abbr,
            pool,
            `${item.full} is abbreviated as ${item.abbr}.`
          );
          if (q) generated.push(q);
        }
      });
    }

    // 2. Timeline (39 items)
    const timeline = kb.timeline || [];
    const allYears = timeline.map((t) => t.year);
    timeline.forEach((item, idx) => {
      if (dFilter !== 'all' && String(item.domain) !== dFilter) return;
      const q = makeGeneratedMcq(
        `gen_tl_${idx}`,
        item.domain || 1,
        'Timeline',
        `In which year/date did this telecom milestone occur? "${item.event}"`,
        item.year,
        allYears,
        `${item.year}: ${item.event}.`
      );
      if (q) generated.push(q);
    });

    // 3. Helplines, Short Codes & Portals (21 items)
    if (dFilter === 'all' || dFilter === '13') {
      const helplines = kb.helplines_and_codes || [];
      const allCodes = helplines.map((h) => h.code);
      helplines.forEach((h, idx) => {
        const q = makeGeneratedMcq(
          `gen_hl_${idx}`,
          13,
          '58',
          `Which helpline or code should be used in this scenario: "${h.scenario}"?`,
          h.code,
          allCodes,
          `${h.code} (${h.category}): ${h.purpose}.`
        );
        if (q) generated.push(q);
      });

      const portals = kb.portals || [];
      const allPortalNames = portals.map((p) => p.portal);
      portals.forEach((p, idx) => {
        const q = makeGeneratedMcq(
          `gen_pt_${idx}`,
          13,
          '58',
          `Which official portal or app is used for: "${p.purpose}"?`,
          p.portal,
          allPortalNames,
          `${p.portal} (Owner: ${p.owner}) — ${p.purpose}.`
        );
        if (q) generated.push(q);
      });
    }

    // 4. Domain Key Terms (for single-domain generated drills)
    if (dFilter !== 'all' && dFilter !== '0' && dFilter !== '13') {
      const domain = (kb.domains || []).find((d) => String(d.id) === dFilter);
      if (domain && Array.isArray(domain.key_terms) && domain.key_terms.length >= 4) {
        const allMeanings = (kb.domains || []).flatMap((d) => (d.key_terms || []).map((k) => k.meaning));
        domain.key_terms.forEach((kt, idx) => {
          const localMeanings = domain.key_terms.map((k) => k.meaning);
          const pool = localMeanings.length >= 4 ? localMeanings : allMeanings;
          const q = makeGeneratedMcq(
            `gen_kt_${domain.id}_${idx}`,
            domain.id,
            domain.pages,
            `[Domain ${domain.code}] What is "${kt.term}"?`,
            kt.meaning,
            pool,
            `${kt.term}: ${kt.meaning}.`
          );
          if (q) generated.push(q);
        });
      }
    }

    return generated;
  }

  function shuffleQuestionOptions(q) {
    const tagged = q.options.map((text, idx) => ({ text, isCorrect: idx === q.answerIndex }));
    const shuffled = shuffle(tagged);
    return {
      ...q,
      options: shuffled.map((o) => o.text),
      answerIndex: shuffled.findIndex((o) => o.isCorrect),
    };
  }

  function buildQuizQuestions({ mode, domain, count, gen }) {
    const curatedPool = state.data.questions
      .filter((q) => {
        if (domain !== 'all' && String(q.domain) !== String(domain)) return false;
        if (mode === 'tricky' && q.difficulty !== 'tricky') return false;
        return true;
      })
      .map(shuffleQuestionOptions);

    const generatedPool = generateDynamicQuestions(domain);

    let combined = [];
    if (gen === 'curated') {
      combined = shuffle(curatedPool);
    } else if (gen === 'generated') {
      combined = shuffle(generatedPool);
    } else if (mode === 'rapid') {
      combined = shuffle([
        ...shuffle(generatedPool).slice(0, Math.ceil(count * 0.6)),
        ...shuffle(curatedPool),
      ]);
    } else {
      const targetGen = Math.max(2, Math.floor(count * 0.35));
      const pickedGen = shuffle(generatedPool).slice(0, targetGen);
      const pickedCurated = shuffle(curatedPool).slice(0, count - pickedGen.length);
      combined = shuffle([...pickedCurated, ...pickedGen]);
      if (combined.length < count) {
        const used = new Set(combined.map((q) => q.id));
        const extra = shuffle([...curatedPool, ...generatedPool]).filter((q) => !used.has(q.id));
        combined = [...combined, ...extra.slice(0, count - combined.length)];
      }
    }

    if (mode === 'tricky' && combined.length < count && gen !== 'generated') {
      const used = new Set(combined.map((q) => q.id));
      const extras = shuffle(
        state.data.questions.filter((q) => domain === 'all' || String(q.domain) === String(domain))
      )
        .filter((q) => !used.has(q.id))
        .map(shuffleQuestionOptions);
      combined = [...combined, ...extras];
    }

    return combined.slice(0, count);
  }

  function startQuiz(config) {
    const mode = config?.mode || $('quizModeSelect')?.value || 'standard';
    const domain = config?.domain !== undefined ? String(config.domain) : $('quizDomainSelect')?.value || 'all';
    const count = Number(config?.count || $('quizCountSelect')?.value || 20);
    const gen = config?.gen || $('quizGenSelect')?.value || 'mixed';

    if ($('quizModeSelect')) $('quizModeSelect').value = mode;
    if ($('quizDomainSelect')) $('quizDomainSelect').value = domain;
    if ($('quizCountSelect')) $('quizCountSelect').value = String(count);
    if ($('quizGenSelect')) $('quizGenSelect').value = gen;

    const questions = buildQuizQuestions({ mode, domain, count, gen });
    if (!questions.length) {
      window.alert('No questions matched those filters. Try selecting "Mixed" or "All Domains".');
      return;
    }

    if (state.quiz.timerId) {
      clearInterval(state.quiz.timerId);
      state.quiz.timerId = null;
    }

    state.quiz = {
      active: true,
      mode,
      domain,
      count: questions.length,
      gen,
      questions,
      currentIndex: 0,
      answers: [],
      timerId: null,
      secondsLeft: mode === 'rapid' ? 60 : mode === 'mock' ? 45 : 0,
      startedAt: Date.now(),
      questionStartedAt: Date.now(),
    };

    $('quizSetupPanel').classList.add('hidden');
    $('quizResultPanel').classList.add('hidden');
    $('quizActivePanel').classList.remove('hidden');

    renderQuizQuestion();
    if (mode === 'mock' || mode === 'rapid') {
      startQuizTimer();
    }
  }

  function startQuizTimer() {
    if (state.quiz.timerId) clearInterval(state.quiz.timerId);
    state.quiz.timerId = setInterval(() => {
      if (!state.quiz.active) {
        clearInterval(state.quiz.timerId);
        state.quiz.timerId = null;
        return;
      }

      state.quiz.secondsLeft -= 1;
      const timerPill = $('quizTimerPill');
      const timerEl = $('quizTimerValue');
      if (timerEl) {
        timerEl.textContent = formatDuration(Math.max(0, state.quiz.secondsLeft));
      }
      if (timerPill) {
        timerPill.classList.toggle('warning', state.quiz.secondsLeft <= 15 && state.quiz.secondsLeft > 8);
        timerPill.classList.toggle('danger', state.quiz.secondsLeft <= 8);
      }

      if (state.quiz.secondsLeft <= 0) {
        if (state.quiz.mode === 'rapid') {
          finishQuiz();
        } else if (state.quiz.mode === 'mock') {
          const idx = state.quiz.currentIndex;
          if (!state.quiz.answers[idx]) {
            state.quiz.answers[idx] = { selectedIndex: -1, isCorrect: false, timedOut: true };
          }
          advanceQuizQuestion();
        }
      }
    }, 1000);
  }

  function renderQuizQuestion() {
    const panel = $('quizActivePanel');
    if (!panel) return;

    const qz = state.quiz;
    const q = qz.questions[qz.currentIndex];
    if (!q) {
      finishQuiz();
      return;
    }

    const ans = qz.answers[qz.currentIndex];
    const isAnswered = Boolean(ans);
    const isMock = qz.mode === 'mock';
    const showFeedback = isAnswered && !isMock;
    const pct = Math.round(((qz.currentIndex + 1) / qz.questions.length) * 100);

    const modeBadge =
      qz.mode === 'mock'
        ? 'Mock Competition (45s/Q)'
        : qz.mode === 'rapid'
        ? '60s Rapid Fire'
        : qz.mode === 'tricky'
        ? 'Tricky / High-Yield'
        : 'Practice Quiz';

    const timerClass =
      qz.secondsLeft <= 8 ? 'danger' : qz.secondsLeft <= 15 ? 'warning' : '';
    const timerHtml =
      qz.mode === 'mock' || qz.mode === 'rapid'
        ? `<div class="timer-pill ${timerClass}" id="quizTimerPill">
             ⏱ <span id="quizTimerValue">${formatDuration(qz.secondsLeft)}</span>
           </div>`
        : `<div class="timer-pill">Untimed</div>`;

    const letters = ['A', 'B', 'C', 'D'];
    const optionsHtml = q.options
      .map((opt, i) => {
        let cls = 'option-btn';
        if (isAnswered) {
          if (isMock) {
            if (ans.selectedIndex === i) cls += ' selected';
          } else {
            if (i === q.answerIndex) cls += ' correct';
            else if (ans.selectedIndex === i) cls += ' wrong';
          }
        }
        return `
          <button type="button" class="${cls}" data-option-idx="${i}" ${isAnswered && !isMock ? 'disabled' : ''}>
            <span class="option-letter">${letters[i]}</span>
            <span>${escapeHtml(opt)}</span>
          </button>
        `;
      })
      .join('');

    const explanationHtml = showFeedback
      ? `<div class="explanation-box ${ans.isCorrect ? 'correct' : 'wrong'}">
           <strong>${ans.isCorrect ? '✓ Correct!' : '✗ Incorrect'}</strong>
           <p style="margin:6px 0 0;">${escapeHtml(q.explanation)}</p>
         </div>`
      : '';

    const isLast = qz.currentIndex >= qz.questions.length - 1;
    const nextBtnLabel = isLast ? 'Finish & View Results' : 'Next Question →';

    panel.innerHTML = `
      <div class="quiz-topbar">
        <div class="quiz-progress-wrap">
          <div class="progress-row">
            <span>Question ${qz.currentIndex + 1} of ${qz.questions.length}</span>
            <span>${pct}%</span>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" style="width:${pct}%"></div>
          </div>
        </div>
        ${timerHtml}
      </div>

      <div class="question-meta">
        <span class="question-badge">${escapeHtml(modeBadge)}</span>
        <span class="question-badge">${escapeHtml(getDomainLabel(q.domain))}</span>
        ${q.page ? `<span class="question-badge">p. ${escapeHtml(q.page)}</span>` : ''}
      </div>

      <div class="question-stem">${escapeHtml(q.question)}</div>

      <div class="options-list" id="quizOptionsList">${optionsHtml}</div>

      ${explanationHtml}

      <div class="quiz-footer">
        <button type="button" class="btn-ghost btn-sm" id="quitQuizBtn">Quit Quiz</button>
        <div class="header-actions">
          ${
            isMock || isAnswered
              ? `<button type="button" class="btn-primary" id="nextQuizBtn">${
                  isAnswered ? nextBtnLabel : 'Skip / Next →'
                }</button>`
              : ''
          }
        </div>
      </div>
    `;
  }

  function handleOptionClick(optIdx) {
    const qz = state.quiz;
    if (!qz.active) return;
    const idx = qz.currentIndex;
    const q = qz.questions[idx];
    if (!q) return;

    if (qz.mode !== 'mock' && qz.answers[idx]) return;

    const isCorrect = optIdx === q.answerIndex;
    qz.answers[idx] = { selectedIndex: optIdx, isCorrect, timedOut: false };
    renderQuizQuestion();
  }

  function advanceQuizQuestion() {
    const qz = state.quiz;
    if (!qz.active) return;

    if (qz.currentIndex >= qz.questions.length - 1) {
      finishQuiz();
      return;
    }

    qz.currentIndex += 1;
    qz.questionStartedAt = Date.now();
    if (qz.mode === 'mock') {
      qz.secondsLeft = 45;
    }
    renderQuizQuestion();
  }

  function quitQuiz() {
    if (state.quiz.timerId) {
      clearInterval(state.quiz.timerId);
      state.quiz.timerId = null;
    }
    state.quiz.active = false;
    $('quizActivePanel').classList.add('hidden');
    $('quizResultPanel').classList.add('hidden');
    $('quizSetupPanel').classList.remove('hidden');
  }

  function finishQuiz() {
    const qz = state.quiz;
    if (!qz.active) return;

    if (qz.timerId) {
      clearInterval(qz.timerId);
      qz.timerId = null;
    }
    qz.active = false;

    const durationSec = Math.max(1, Math.round((Date.now() - qz.startedAt) / 1000));
    const evaluatedCount =
      qz.mode === 'rapid' ? Math.max(1, qz.answers.filter(Boolean).length) : qz.questions.length;

    let correctCount = 0;
    const domainBreakdown = {};

    for (let i = 0; i < evaluatedCount; i++) {
      const q = qz.questions[i];
      const ans = qz.answers[i] || { selectedIndex: -1, isCorrect: false, timedOut: false };
      if (ans.isCorrect) correctCount++;

      const dKey = String(q.domain);
      if (!domainBreakdown[dKey]) {
        domainBreakdown[dKey] = { domain: q.domain, total: 0, correct: 0 };
      }
      domainBreakdown[dKey].total += 1;
      if (ans.isCorrect) domainBreakdown[dKey].correct += 1;
    }

    const accuracy = Math.round((correctCount / evaluatedCount) * 100);
    const completionBonus = qz.mode === 'mock' || qz.mode === 'rapid' ? 30 : 15;
    const xpEarned = correctCount * 10 + completionBonus;

    awardXp(xpEarned);
    touchStreak();

    state.progress.quiz_history.push({
      id: `qh_${Date.now()}`,
      timestamp: Date.now(),
      mode: qz.mode,
      domain: qz.domain,
      total: evaluatedCount,
      correct: correctCount,
      accuracy,
      xp: xpEarned,
      durationSec,
    });
    if (state.progress.quiz_history.length > 100) {
      state.progress.quiz_history = state.progress.quiz_history.slice(-100);
    }

    saveProgress(true);
    updateStatsUI();

    renderQuizResults({
      questions: qz.questions.slice(0, evaluatedCount),
      answers: qz.answers.slice(0, evaluatedCount),
      correctCount,
      total: evaluatedCount,
      accuracy,
      xpEarned,
      durationSec,
      mode: qz.mode,
      domainBreakdown,
    });
  }

  function renderQuizResults(res) {
    $('quizActivePanel').classList.add('hidden');
    $('quizSetupPanel').classList.add('hidden');
    const panel = $('quizResultPanel');
    panel.classList.remove('hidden');

    const breakdownCards = Object.values(res.domainBreakdown)
      .sort((a, b) => Number(a.domain) - Number(b.domain))
      .map((b) => {
        const pct = Math.round((b.correct / b.total) * 100);
        return `
          <div class="breakdown-row">
            <div class="progress-row">
              <span>${escapeHtml(getDomainLabel(b.domain))}</span>
              <span>${b.correct}/${b.total} (${pct}%)</span>
            </div>
            <div class="progress-bar" style="margin-top:6px;">
              <div class="progress-fill" style="width:${pct}%"></div>
            </div>
          </div>
        `;
      })
      .join('');

    const missedItems = [];
    const allReviewItems = [];
    res.questions.forEach((q, i) => {
      const ans = res.answers[i] || { selectedIndex: -1, isCorrect: false, timedOut: false };
      const chosenText =
        ans.selectedIndex >= 0 && q.options[ans.selectedIndex] !== undefined
          ? q.options[ans.selectedIndex]
          : ans.timedOut
          ? 'Timed out (no answer)'
          : 'Not answered';
      const itemHtml = `
        <div class="review-item ${ans.isCorrect ? 'correct' : 'wrong'}">
          <div class="question-meta">
            <span class="question-badge">${escapeHtml(getDomainLabel(q.domain))}</span>
            <span class="score-pill ${ans.isCorrect ? 'high' : 'low'}">
              ${ans.isCorrect ? 'Correct' : 'Missed'}
            </span>
          </div>
          <p><strong>Q${i + 1}.</strong> ${escapeHtml(q.question)}</p>
          <p>
            Your answer: <strong>${escapeHtml(chosenText)}</strong>
            ${
              !ans.isCorrect
                ? ` • Correct answer: <strong>${escapeHtml(q.options[q.answerIndex])}</strong>`
                : ''
            }
          </p>
          <p class="muted" style="margin-bottom:0;">${escapeHtml(q.explanation)}</p>
        </div>
      `;
      allReviewItems.push(itemHtml);
      if (!ans.isCorrect) missedItems.push(itemHtml);
    });

    panel.innerHTML = `
      <div class="quiz-result-hero">
        <div style="display:flex; align-items:center; gap:18px; flex-wrap:wrap;">
          <div class="result-score-circle" style="--pct:${res.accuracy}">
            <span class="result-score-text">${res.accuracy}%</span>
          </div>
          <div>
            <span class="pill-badge">${escapeHtml(res.mode.toUpperCase())} QUIZ COMPLETE</span>
            <h2 style="margin-top:8px;">Score: ${res.correctCount} / ${res.total}</h2>
            <p class="muted" style="margin:0;">Time: ${formatDuration(res.durationSec)} • Earned <strong>+${res.xpEarned} XP</strong></p>
          </div>
        </div>
        <div class="header-actions">
          <button type="button" class="btn-primary" id="retryQuizBtn">Retry Same Setup</button>
          <button type="button" class="btn-secondary" id="newQuizBtn">New Quiz Setup</button>
          <button type="button" class="btn-ghost" onclick="app.switchView('dashboard')">Dashboard</button>
        </div>
      </div>

      <h3>Per-Domain Breakdown</h3>
      <div class="breakdown-grid">${breakdownCards}</div>

      <div class="section-title-row">
        <h3>${missedItems.length ? `Missed Questions Review (${missedItems.length})` : 'Perfect Score — All Questions Correct!'}</h3>
        ${
          missedItems.length && res.mode === 'mock'
            ? '<button type="button" class="btn-ghost btn-sm" id="toggleAllReviewBtn">Show All Questions</button>'
            : ''
        }
      </div>
      <div id="quizReviewList" class="review-list">
        ${missedItems.length ? missedItems.join('') : allReviewItems.join('')}
      </div>
    `;

    const toggleBtn = $('toggleAllReviewBtn');
    if (toggleBtn) {
      let showingAll = false;
      toggleBtn.addEventListener('click', () => {
        showingAll = !showingAll;
        $('quizReviewList').innerHTML = showingAll ? allReviewItems.join('') : missedItems.join('');
        toggleBtn.textContent = showingAll ? `Show Missed Only (${missedItems.length})` : 'Show All Questions';
      });
    }
  }

  /* ========================================================================
   * 10. MEMORY DRILLS
   * ====================================================================== */

  function getMasteredAbbrSet() {
    const arr = state.progress.masked_domains?.abbreviations;
    return new Set(Array.isArray(arr) ? arr : []);
  }

  function toggleAbbrMastered(abbr) {
    const set = getMasteredAbbrSet();
    if (set.has(abbr)) {
      set.delete(abbr);
    } else {
      set.add(abbr);
      awardXp(3);
      touchStreak();
    }
    if (!state.progress.masked_domains) state.progress.masked_domains = {};
    state.progress.masked_domains.abbreviations = Array.from(set);
    saveProgress(false);
    updateStatsUI();
    renderDrillsView();
  }

  function renderDrillsView() {
    document.querySelectorAll('#drillTabs .tab-pill').forEach((btn) => {
      btn.classList.toggle('active', btn.dataset.drill === state.drills.activeDrill);
    });

    const container = $('drillContent');
    if (!container) return;

    if (state.drills.activeDrill === 'abbreviations') {
      renderAbbrDrill(container);
    } else if (state.drills.activeDrill === 'helplines') {
      renderHelplinesDrill(container);
    } else {
      renderTimelineDrill(container);
    }
  }

  function renderAbbrDrill(container) {
    const allAbbrs = state.data.kb?.abbreviations || [];
    const masteredSet = getMasteredAbbrSet();
    const filterQ = state.drills.abbrFilter.trim().toLowerCase();
    const statusFilter = state.drills.abbrStatusFilter;

    const filtered = allAbbrs.filter((item) => {
      const isMastered = masteredSet.has(item.abbr);
      if (statusFilter === 'mastered' && !isMastered) return false;
      if (statusFilter === 'unmastered' && isMastered) return false;
      if (filterQ) {
        return (
          item.abbr.toLowerCase().includes(filterQ) ||
          item.full.toLowerCase().includes(filterQ)
        );
      }
      return true;
    });

    const mode = state.drills.abbrCoverMode;
    const hideAbbr = mode === 'hide_abbr';
    const hideFull = mode === 'hide_expansions';

    container.innerHTML = `
      <div class="drill-toolbar">
        <div class="drill-mode-group tab-pills">
          <button type="button" class="tab-pill ${hideFull ? 'active' : ''}" data-cover-mode="hide_expansions">
            Hide Expansions
          </button>
          <button type="button" class="tab-pill ${hideAbbr ? 'active' : ''}" data-cover-mode="hide_abbr">
            Hide Abbreviations
          </button>
          <button type="button" class="tab-pill ${mode === 'show_all' ? 'active' : ''}" data-cover-mode="show_all">
            Show All
          </button>
        </div>

        <input type="search" id="abbrSearchInput" class="search-input drill-filter-input" placeholder="Filter abbreviations..." value="${escapeHtml(
          state.drills.abbrFilter
        )}" />

        <select id="abbrStatusSelect" class="select-input">
          <option value="all" ${statusFilter === 'all' ? 'selected' : ''}>All (${allAbbrs.length})</option>
          <option value="unmastered" ${statusFilter === 'unmastered' ? 'selected' : ''}>Unmastered (${
            allAbbrs.length - masteredSet.size
          })</option>
          <option value="mastered" ${statusFilter === 'mastered' ? 'selected' : ''}>Mastered (${masteredSet.size})</option>
        </select>
      </div>

      <p class="muted">
        Mastered: <strong>${masteredSet.size} / ${allAbbrs.length}</strong> • Click any blurred cell to peek.
      </p>

      <table class="abbr-table">
        <thead>
          <tr>
            <th>Abbreviation</th>
            <th>Expansion (Full Form)</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          ${
            filtered.length
              ? filtered
                  .map((item) => {
                    const isM = masteredSet.has(item.abbr);
                    return `
                      <tr class="abbr-row ${isM ? 'mastered' : ''}">
                        <td>
                          <span class="${hideAbbr ? 'masked-cell masked' : ''}" ${
                            hideAbbr ? 'tabindex="0" title="Click to peek"' : ''
                          }>
                            <strong>${escapeHtml(item.abbr)}</strong>
                          </span>
                        </td>
                        <td>
                          <span class="${hideFull ? 'masked-cell masked' : ''}" ${
                            hideFull ? 'tabindex="0" title="Click to peek"' : ''
                          }>
                            ${escapeHtml(item.full)}
                          </span>
                        </td>
                        <td>
                          <button type="button" class="btn-sm ${isM ? 'btn-primary' : 'btn-ghost'}" data-master-abbr="${escapeHtml(
                            item.abbr
                          )}">
                            ${isM ? '✓ Mastered' : 'Mark Mastered'}
                          </button>
                        </td>
                      </tr>
                    `;
                  })
                  .join('')
              : '<tr><td colspan="3" class="muted">No abbreviations match your filter.</td></tr>'
          }
        </tbody>
      </table>
    `;
  }

  function createHelplineScenario() {
    const kb = state.data.kb || {};
    const helplines = (kb.helplines_and_codes || []).map((h) => ({
      kind: 'Helpline / Code',
      prompt: h.scenario,
      answer: h.code,
      detail: `${h.code} (${h.category}): ${h.purpose}`,
    }));
    const portals = (kb.portals || []).map((p) => ({
      kind: 'Official Portal',
      prompt: p.purpose,
      answer: p.portal,
      detail: `${p.portal} (${p.owner}): ${p.purpose}`,
    }));
    const combined = [...helplines, ...portals];
    if (!combined.length) return null;

    const target = combined[Math.floor(Math.random() * combined.length)];
    const samePool = combined.filter((x) => x.kind === target.kind).map((x) => x.answer);
    const distractors = pickDistinctDistractors(samePool, target.answer, 3);
    const options = shuffle([target.answer, ...distractors]);

    return {
      target,
      options,
      chosen: null,
    };
  }

  function renderHelplinesDrill(container) {
    if (!state.drills.helplineScenario) {
      state.drills.helplineScenario = createHelplineScenario();
    }
    const sc = state.drills.helplineScenario;
    const score = state.drills.helplineScore;
    const kb = state.data.kb || {};
    const helplines = kb.helplines_and_codes || [];
    const portals = kb.portals || [];

    const matcherHtml = sc
      ? `
        <div class="scenario-box">
          <div class="quiz-topbar" style="margin-bottom:8px;">
            <span class="pill-badge">Which One When? (${escapeHtml(sc.target.kind)})</span>
            <span class="score-pill">Score: ${score.correct} / ${score.total}</span>
          </div>
          <h3>${escapeHtml(sc.target.prompt)}</h3>
          <div class="scenario-options">
            ${sc.options
              .map((opt) => {
                let cls = 'option-btn';
                if (sc.chosen !== null) {
                  if (opt === sc.target.answer) cls += ' correct';
                  else if (opt === sc.chosen) cls += ' wrong';
                }
                return `
                  <button type="button" class="${cls}" data-hl-opt="${escapeHtml(opt)}" ${
                  sc.chosen !== null ? 'disabled' : ''
                }>
                    <strong>${escapeHtml(opt)}</strong>
                  </button>
                `;
              })
              .join('')}
          </div>
          ${
            sc.chosen !== null
              ? `<div class="explanation-box ${sc.chosen === sc.target.answer ? 'correct' : 'wrong'}">
                   <strong>${sc.chosen === sc.target.answer ? '✓ Spot on!' : '✗ Not quite'}</strong>
                   <p style="margin:6px 0 10px;">${escapeHtml(sc.target.detail)}</p>
                   <button type="button" class="btn-primary btn-sm" id="nextHelplineBtn">Next Scenario →</button>
                 </div>`
              : ''
          }
        </div>
      `
      : '';

    container.innerHTML = `
      ${matcherHtml}

      <h3 style="margin-top:8px;">Helplines, Short Codes & USSD (${helplines.length})</h3>
      <div class="helpline-grid">
        ${helplines
          .map(
            (h) => `
            <div class="helpline-card">
              <div class="domain-card-top">
                <span class="code-badge">${escapeHtml(h.code)}</span>
                <span class="pill-badge">${escapeHtml(h.category)}</span>
              </div>
              <p style="margin:0;">${escapeHtml(h.purpose)}</p>
              <div class="muted">When: ${escapeHtml(h.scenario)}</div>
            </div>
          `
          )
          .join('')}
      </div>

      <h3 style="margin-top:24px;">Official Portals & Apps (${portals.length})</h3>
      <div class="helpline-grid">
        ${portals
          .map(
            (p) => `
            <div class="portal-card">
              <div class="domain-card-top">
                <span class="code-badge">${escapeHtml(p.portal)}</span>
                <span class="pill-badge">${escapeHtml(p.owner)}</span>
              </div>
              <p style="margin:0;">${escapeHtml(p.purpose)}</p>
            </div>
          `
          )
          .join('')}
      </div>
    `;
  }

  function createTimelineQuiz(mode) {
    const timeline = state.data.kb?.timeline || [];
    if (timeline.length < 4) return null;

    if (mode === 'order') {
      const pool = shuffle(timeline.map((t, idx) => ({ ...t, origIdx: idx })));
      const chosen = [];
      const usedBaseYears = new Set();
      for (const item of pool) {
        const yBase = String(item.year).slice(0, 4);
        if (!usedBaseYears.has(yBase)) {
          usedBaseYears.add(yBase);
          chosen.push(item);
          if (chosen.length === 3) break;
        }
      }
      const correctOrder = chosen.slice().sort((a, b) => a.origIdx - b.origIdx);
      return {
        mode: 'order',
        items: shuffle(chosen),
        correctIds: correctOrder.map((c) => c.origIdx),
        userOrder: [],
        submitted: false,
      };
    }

    const target = timeline[Math.floor(Math.random() * timeline.length)];
    const distractors = pickDistinctDistractors(
      timeline.map((t) => t.year),
      target.year,
      3
    );
    return {
      mode: 'year',
      target,
      options: shuffle([target.year, ...distractors]),
      chosen: null,
    };
  }

  function renderTimelineDrill(container) {
    const timeline = state.data.kb?.timeline || [];
    if (!state.drills.timelineQuiz || state.drills.timelineQuiz.mode !== state.drills.timelineMode) {
      state.drills.timelineQuiz = createTimelineQuiz(state.drills.timelineMode);
    }

    const tq = state.drills.timelineQuiz;
    const score = state.drills.timelineScore;
    let quizBoxHtml = '';

    if (tq && tq.mode === 'year') {
      quizBoxHtml = `
        <div class="timeline-drill-card">
          <div class="quiz-topbar" style="margin-bottom:8px;">
            <span class="pill-badge">Guess the Year</span>
            <span class="score-pill">Score: ${score.correct} / ${score.total}</span>
          </div>
          <h3>${escapeHtml(tq.target.event)}</h3>
          <div class="scenario-options">
            ${tq.options
              .map((yr) => {
                let cls = 'option-btn';
                if (tq.chosen !== null) {
                  if (yr === tq.target.year) cls += ' correct';
                  else if (yr === tq.chosen) cls += ' wrong';
                }
                return `
                  <button type="button" class="${cls}" data-tl-year="${escapeHtml(yr)}" ${
                  tq.chosen !== null ? 'disabled' : ''
                }>
                    <strong>${escapeHtml(yr)}</strong>
                  </button>
                `;
              })
              .join('')}
          </div>
          ${
            tq.chosen !== null
              ? `<div class="explanation-box ${tq.chosen === tq.target.year ? 'correct' : 'wrong'}">
                   <strong>${tq.chosen === tq.target.year ? '✓ Correct!' : `✗ Answer: ${escapeHtml(tq.target.year)}`}</strong>
                   <p style="margin:6px 0 10px;">${escapeHtml(tq.target.year)} — ${escapeHtml(tq.target.event)}</p>
                   <button type="button" class="btn-primary btn-sm" id="nextTimelineBtn">Next Milestone →</button>
                 </div>`
              : ''
          }
        </div>
      `;
    } else if (tq && tq.mode === 'order') {
      const isCorrect =
        tq.submitted &&
        tq.userOrder.length === tq.correctIds.length &&
        tq.userOrder.every((id, i) => id === tq.correctIds[i]);

      quizBoxHtml = `
        <div class="timeline-drill-card">
          <div class="quiz-topbar" style="margin-bottom:8px;">
            <span class="pill-badge">Order Events (Earliest → Latest)</span>
            <span class="score-pill">Score: ${score.correct} / ${score.total}</span>
          </div>
          <h3>Click the 3 milestones in chronological order (1st, 2nd, 3rd):</h3>
          <div class="options-list" style="margin-top:12px;">
            ${tq.items
              .map((item) => {
                const pos = tq.userOrder.indexOf(item.origIdx);
                const badge = pos >= 0 ? String(pos + 1) : '—';
                let cls = 'option-btn';
                if (pos >= 0) cls += ' selected';
                if (tq.submitted) {
                  const truePos = tq.correctIds.indexOf(item.origIdx);
                  cls += pos === truePos ? ' correct' : ' wrong';
                }
                return `
                  <button type="button" class="${cls}" data-tl-order-id="${item.origIdx}" ${
                  tq.submitted ? 'disabled' : ''
                }>
                    <span class="option-letter">${badge}</span>
                    <span style="flex:1;">${escapeHtml(item.event)}</span>
                    ${tq.submitted ? `<span class="pill-badge">${escapeHtml(item.year)}</span>` : ''}
                  </button>
                `;
              })
              .join('')}
          </div>
          <div class="header-actions" style="margin-top:12px;">
            ${
              !tq.submitted
                ? `<button type="button" class="btn-ghost btn-sm" id="clearOrderBtn">Clear Selection</button>
                   <button type="button" class="btn-primary btn-sm" id="checkOrderBtn" ${
                     tq.userOrder.length === tq.items.length ? '' : 'disabled'
                   }>Check Order</button>`
                : `<span class="score-pill ${isCorrect ? 'high' : 'low'}">${
                     isCorrect ? '✓ Perfect Chronology!' : '✗ Check the years shown above'
                   }</span>
                   <button type="button" class="btn-primary btn-sm" id="nextTimelineBtn">Next Set →</button>`
            }
          </div>
        </div>
      `;
    }

    const filterD = state.drills.timelineFilterDomain;
    const filteredTimeline = timeline.filter(
      (t) => filterD === 'all' || String(t.domain) === String(filterD)
    );
    const domainsUsed = Array.from(new Set(timeline.map((t) => t.domain))).sort((a, b) => a - b);

    container.innerHTML = `
      <div class="drill-toolbar">
        <div class="drill-mode-group tab-pills">
          <button type="button" class="tab-pill ${state.drills.timelineMode === 'year' ? 'active' : ''}" data-tl-mode="year">
            Guess the Year
          </button>
          <button type="button" class="tab-pill ${state.drills.timelineMode === 'order' ? 'active' : ''}" data-tl-mode="order">
            Order Events
          </button>
        </div>
        <select id="timelineDomainFilter" class="select-input">
          <option value="all">All Timeline Domains (${timeline.length})</option>
          ${domainsUsed
            .map((dId) => `<option value="${dId}" ${String(filterD) === String(dId) ? 'selected' : ''}>${escapeHtml(getDomainLabel(dId))}</option>`)
            .join('')}
        </select>
      </div>

      ${quizBoxHtml}

      <h3>Chronology Explorer (${filteredTimeline.length} milestones)</h3>
      <div class="timeline-list">
        ${filteredTimeline
          .map(
            (t) => `
            <div class="timeline-item">
              <span class="timeline-dot"></span>
              <span class="timeline-year">${escapeHtml(t.year)}</span>
              <div class="timeline-body">${escapeHtml(t.event)}</div>
              <button type="button" class="btn-ghost btn-sm" onclick="app.openDomainStudy(${Number(t.domain)})">
                ${escapeHtml(getDomainLabel(t.domain))}
              </button>
            </div>
          `
          )
          .join('')}
      </div>
    `;
  }

  /* ========================================================================
   * 11. INSTANT SEARCH
   * ====================================================================== */

  function performSearch(query) {
    const q = (query || '').trim().toLowerCase();
    if (!q) return [];

    const kb = state.data.kb || {};
    const results = [];

    for (const d of kb.domains || []) {
      const domainLabel = `Domain ${d.code}`;
      if (
        (d.title || '').toLowerCase().includes(q) ||
        (d.tagline || '').toLowerCase().includes(q)
      ) {
        results.push({
          type: domainLabel,
          title: d.title,
          snippet: d.tagline,
          domainId: d.id,
        });
      }

      for (const sec of d.sections || []) {
        for (const pt of sec.points || []) {
          if (pt.toLowerCase().includes(q)) {
            results.push({
              type: `${domainLabel} • Note`,
              title: sec.heading,
              snippet: pt,
              domainId: d.id,
            });
          }
        }
      }

      for (const c of d.callouts || []) {
        if ((c.title || '').toLowerCase().includes(q) || (c.text || '').toLowerCase().includes(q)) {
          results.push({
            type: `${domainLabel} • Callout`,
            title: c.title,
            snippet: c.text,
            domainId: d.id,
          });
        }
      }

      for (const kt of d.key_terms || []) {
        if ((kt.term || '').toLowerCase().includes(q) || (kt.meaning || '').toLowerCase().includes(q)) {
          results.push({
            type: `${domainLabel} • Key Term`,
            title: kt.term,
            snippet: kt.meaning,
            domainId: d.id,
          });
        }
      }

      for (const rev of d.quick_revision || []) {
        if (rev.toLowerCase().includes(q)) {
          results.push({
            type: `${domainLabel} • Revision`,
            title: d.title,
            snippet: rev,
            domainId: d.id,
          });
        }
      }
    }

    for (const t of kb.timeline || []) {
      if ((t.year || '').toLowerCase().includes(q) || (t.event || '').toLowerCase().includes(q)) {
        results.push({
          type: 'Timeline',
          title: t.year,
          snippet: t.event,
          domainId: t.domain,
          drill: 'timeline',
        });
      }
    }

    for (const h of kb.helplines_and_codes || []) {
      if (
        (h.code || '').toLowerCase().includes(q) ||
        (h.purpose || '').toLowerCase().includes(q) ||
        (h.scenario || '').toLowerCase().includes(q)
      ) {
        results.push({
          type: `Appendix A • ${h.category}`,
          title: h.code,
          snippet: `${h.purpose} (Scenario: ${h.scenario})`,
          drill: 'helplines',
        });
      }
    }

    for (const p of kb.portals || []) {
      if (
        (p.portal || '').toLowerCase().includes(q) ||
        (p.owner || '').toLowerCase().includes(q) ||
        (p.purpose || '').toLowerCase().includes(q)
      ) {
        results.push({
          type: 'Appendix A • Portal',
          title: `${p.portal} (${p.owner})`,
          snippet: p.purpose,
          drill: 'helplines',
        });
      }
    }

    for (const a of kb.abbreviations || []) {
      if ((a.abbr || '').toLowerCase().includes(q) || (a.full || '').toLowerCase().includes(q)) {
        results.push({
          type: 'Appendix B • Abbreviation',
          title: a.abbr,
          snippet: a.full,
          drill: 'abbreviations',
        });
      }
    }

    for (const mcq of state.data.questions || []) {
      const hay = `${mcq.question} ${(mcq.options || []).join(' ')} ${mcq.explanation || ''}`.toLowerCase();
      if (hay.includes(q)) {
        results.push({
          type: `MCQ • ${getDomainLabel(mcq.domain)}`,
          title: mcq.question,
          snippet: `Answer: ${mcq.options[mcq.answerIndex]} — ${mcq.explanation}`,
          domainId: mcq.domain >= 1 && mcq.domain <= 12 ? mcq.domain : null,
        });
      }
    }

    return results;
  }

  function renderSearchResults(query) {
    const out = $('searchResults');
    if (!out) return;

    const trimmed = (query || '').trim();
    if (!trimmed) {
      out.innerHTML =
        '<p class="muted">Type at least 1 character to search across all 12 domains, Appendix A, Appendix B, Timeline, and MCQs.</p>';
      return;
    }

    const matches = performSearch(trimmed);
    if (!matches.length) {
      out.innerHTML = `<p class="muted">No matches found for "<strong>${escapeHtml(trimmed)}</strong>".</p>`;
      return;
    }

    const capped = matches.slice(0, 60);
    out.innerHTML = `
      <div class="search-summary">
        Found ${matches.length} result${matches.length === 1 ? '' : 's'}${
          matches.length > 60 ? ' (showing top 60)' : ''
        }
      </div>
      ${capped
        .map((r) => {
          let actionBtn = '';
          if (r.domainId) {
            actionBtn = `<button type="button" class="btn-secondary btn-sm" onclick="app.openDomainStudy(${Number(
              r.domainId
            )})">Open Domain</button>`;
          } else if (r.drill) {
            actionBtn = `<button type="button" class="btn-secondary btn-sm" onclick="app.openDrill('${escapeHtml(
              r.drill
            )}')">Open in Drills</button>`;
          }
          return `
            <article class="search-result-card">
              <div class="search-result-header">
                <span class="search-domain-badge">${escapeHtml(r.type)}</span>
                ${actionBtn}
              </div>
              <h4>${highlightMatch(r.title, trimmed)}</h4>
              <p class="search-snippet">${highlightMatch(r.snippet, trimmed)}</p>
            </article>
          `;
        })
        .join('')}
    `;
  }

  /* ========================================================================
   * 12. EVENT BINDING & PUBLIC API
   * ====================================================================== */

  function bindEvents() {
    const nav = $('navList');
    if (nav) {
      nav.addEventListener('click', (e) => {
        const btn = e.target.closest('.nav-btn');
        if (btn && btn.dataset.view) {
          switchView(btn.dataset.view);
        }
      });
    }

    const resetBtn = $('resetProgressBtn');
    if (resetBtn) {
      resetBtn.addEventListener('click', resetProgress);
    }

    const blurToggle = $('memoryBlurToggle');
    if (blurToggle) {
      blurToggle.addEventListener('change', (e) => {
        state.study.blurEnabled = Boolean(e.target.checked);
        renderStudyView();
      });
    }

    const studyList = $('studyDomainList');
    if (studyList) {
      studyList.addEventListener('click', (e) => {
        const btn = e.target.closest('[data-study-domain]');
        if (!btn) return;
        const val = btn.dataset.studyDomain;
        state.study.selectedDomainId = val === 'appendices' ? 'appendices' : Number(val);
        state.study.activeTab = 'notes';
        renderStudyView();
      });
    }

    const studyReader = $('studyReader');
    if (studyReader) {
      studyReader.addEventListener('click', (e) => {
        const tabBtn = e.target.closest('[data-study-tab]');
        if (tabBtn) {
          state.study.activeTab = tabBtn.dataset.studyTab;
          renderStudyView();
          return;
        }
        const mask = e.target.closest('.blur-mask');
        if (mask) {
          mask.classList.toggle('revealed');
        }
      });
    }

    const fcDomain = $('fcDomainFilter');
    if (fcDomain) {
      fcDomain.addEventListener('change', (e) => {
        state.flashcards.domainFilter = e.target.value;
        rebuildFlashcardQueue();
        renderFlashcardView();
      });
    }

    const fcType = $('fcTypeFilter');
    if (fcType) {
      fcType.addEventListener('change', (e) => {
        state.flashcards.typeFilter = e.target.value;
        rebuildFlashcardQueue();
        renderFlashcardView();
      });
    }

    const fcDue = $('fcDueOnlyToggle');
    if (fcDue) {
      fcDue.addEventListener('change', (e) => {
        state.flashcards.dueOnly = Boolean(e.target.checked);
        rebuildFlashcardQueue();
        renderFlashcardView();
      });
    }

    const fcStage = $('flashcardStage');
    if (fcStage) {
      fcStage.addEventListener('click', (e) => {
        if (e.target.closest('#fcHintBtn')) {
          e.stopPropagation();
          state.flashcards.showHint = true;
          renderFlashcardView();
          return;
        }
        if (e.target.closest('#fcFlipBtn') || e.target.closest('#activeFlashcard')) {
          flipCard();
          return;
        }
        if (e.target.closest('#fcPrevBtn')) {
          if (state.flashcards.sessionIndex > 0) {
            state.flashcards.sessionIndex -= 1;
            state.flashcards.flipped = false;
            state.flashcards.showHint = false;
            renderFlashcardView();
          }
          return;
        }
        if (e.target.closest('#fcSkipBtn')) {
          if (state.flashcards.queue.length > 1) {
            state.flashcards.sessionIndex =
              (state.flashcards.sessionIndex + 1) % state.flashcards.queue.length;
            state.flashcards.flipped = false;
            state.flashcards.showHint = false;
            renderFlashcardView();
          }
          return;
        }
        const gradeBtn = e.target.closest('[data-grade]');
        if (gradeBtn && !gradeBtn.disabled) {
          gradeCard(Number(gradeBtn.dataset.grade));
        }
      });
    }

    document.addEventListener('keydown', (e) => {
      if (state.currentView !== 'flashcards') return;
      const tag = document.activeElement?.tagName;
      if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
      if (!state.flashcards.queue.length) return;

      if (e.code === 'Space') {
        e.preventDefault();
        flipCard();
        return;
      }

      if (state.flashcards.flipped) {
        const keyMap = { '1': 1, '2': 3, '3': 4, '4': 5 };
        if (keyMap[e.key]) {
          e.preventDefault();
          gradeCard(keyMap[e.key]);
        }
      }
    });

    const startQuizBtn = $('startQuizBtn');
    if (startQuizBtn) {
      startQuizBtn.addEventListener('click', () => startQuiz());
    }

    const quizActivePanel = $('quizActivePanel');
    if (quizActivePanel) {
      quizActivePanel.addEventListener('click', (e) => {
        const optBtn = e.target.closest('[data-option-idx]');
        if (optBtn && !optBtn.disabled) {
          handleOptionClick(Number(optBtn.dataset.optionIdx));
          return;
        }
        if (e.target.closest('#nextQuizBtn')) {
          advanceQuizQuestion();
          return;
        }
        if (e.target.closest('#quitQuizBtn')) {
          quitQuiz();
        }
      });
    }

    const quizResultPanel = $('quizResultPanel');
    if (quizResultPanel) {
      quizResultPanel.addEventListener('click', (e) => {
        if (e.target.closest('#retryQuizBtn')) {
          startQuiz({
            mode: state.quiz.mode,
            domain: state.quiz.domain,
            count: state.quiz.count,
            gen: state.quiz.gen,
          });
          return;
        }
        if (e.target.closest('#newQuizBtn')) {
          quizResultPanel.classList.add('hidden');
          $('quizSetupPanel').classList.remove('hidden');
        }
      });
    }

    const drillTabs = $('drillTabs');
    if (drillTabs) {
      drillTabs.addEventListener('click', (e) => {
        const btn = e.target.closest('[data-drill]');
        if (!btn) return;
        state.drills.activeDrill = btn.dataset.drill;
        renderDrillsView();
      });
    }

    const drillContent = $('drillContent');
    if (drillContent) {
      drillContent.addEventListener('click', (e) => {
        const coverBtn = e.target.closest('[data-cover-mode]');
        if (coverBtn) {
          state.drills.abbrCoverMode = coverBtn.dataset.coverMode;
          renderDrillsView();
          return;
        }

        const maskedCell = e.target.closest('.masked-cell.masked');
        if (maskedCell) {
          maskedCell.classList.toggle('peeked');
          return;
        }

        const masterBtn = e.target.closest('[data-master-abbr]');
        if (masterBtn) {
          toggleAbbrMastered(masterBtn.dataset.masterAbbr);
          return;
        }

        const hlOpt = e.target.closest('[data-hl-opt]');
        if (hlOpt && state.drills.helplineScenario && state.drills.helplineScenario.chosen === null) {
          const val = hlOpt.dataset.hlOpt;
          const sc = state.drills.helplineScenario;
          sc.chosen = val;
          state.drills.helplineScore.total += 1;
          if (val === sc.target.answer) {
            state.drills.helplineScore.correct += 1;
            awardXp(5);
            touchStreak();
            saveProgress(false);
          }
          renderDrillsView();
          return;
        }

        if (e.target.closest('#nextHelplineBtn')) {
          state.drills.helplineScenario = createHelplineScenario();
          renderDrillsView();
          return;
        }

        const tlModeBtn = e.target.closest('[data-tl-mode]');
        if (tlModeBtn) {
          state.drills.timelineMode = tlModeBtn.dataset.tlMode;
          state.drills.timelineQuiz = createTimelineQuiz(state.drills.timelineMode);
          renderDrillsView();
          return;
        }

        const tlYearBtn = e.target.closest('[data-tl-year]');
        if (tlYearBtn && state.drills.timelineQuiz && state.drills.timelineQuiz.chosen === null) {
          const yr = tlYearBtn.dataset.tlYear;
          const tq = state.drills.timelineQuiz;
          tq.chosen = yr;
          state.drills.timelineScore.total += 1;
          if (yr === tq.target.year) {
            state.drills.timelineScore.correct += 1;
            awardXp(5);
            touchStreak();
            saveProgress(false);
          }
          renderDrillsView();
          return;
        }

        const tlOrderBtn = e.target.closest('[data-tl-order-id]');
        if (tlOrderBtn && state.drills.timelineQuiz && !state.drills.timelineQuiz.submitted) {
          const id = Number(tlOrderBtn.dataset.tlOrderId);
          const order = state.drills.timelineQuiz.userOrder;
          const idx = order.indexOf(id);
          if (idx >= 0) {
            order.splice(idx, 1);
          } else {
            order.push(id);
          }
          renderDrillsView();
          return;
        }

        if (e.target.closest('#clearOrderBtn') && state.drills.timelineQuiz) {
          state.drills.timelineQuiz.userOrder = [];
          renderDrillsView();
          return;
        }

        if (e.target.closest('#checkOrderBtn') && state.drills.timelineQuiz) {
          const tq = state.drills.timelineQuiz;
          if (tq.userOrder.length === tq.correctIds.length) {
            tq.submitted = true;
            state.drills.timelineScore.total += 1;
            const ok = tq.userOrder.every((id, i) => id === tq.correctIds[i]);
            if (ok) {
              state.drills.timelineScore.correct += 1;
              awardXp(10);
              touchStreak();
              saveProgress(false);
            }
            renderDrillsView();
          }
          return;
        }

        if (e.target.closest('#nextTimelineBtn')) {
          state.drills.timelineQuiz = createTimelineQuiz(state.drills.timelineMode);
          renderDrillsView();
        }
      });

      drillContent.addEventListener('input', (e) => {
        if (e.target && e.target.id === 'abbrSearchInput') {
          const cursor = e.target.selectionStart;
          state.drills.abbrFilter = e.target.value;
          renderDrillsView();
          const reInput = $('abbrSearchInput');
          if (reInput) {
            reInput.focus();
            if (typeof cursor === 'number') {
              reInput.setSelectionRange(cursor, cursor);
            }
          }
        }
      });

      drillContent.addEventListener('change', (e) => {
        if (e.target && e.target.id === 'abbrStatusSelect') {
          state.drills.abbrStatusFilter = e.target.value;
          renderDrillsView();
          return;
        }
        if (e.target && e.target.id === 'timelineDomainFilter') {
          state.drills.timelineFilterDomain = e.target.value;
          renderDrillsView();
        }
      });
    }

    const searchInput = $('globalSearchInput');
    if (searchInput) {
      searchInput.addEventListener('input', (e) => {
        state.search.query = e.target.value;
        if (state.search.debounceId) clearTimeout(state.search.debounceId);
        state.search.debounceId = setTimeout(() => {
          renderSearchResults(state.search.query);
        }, 160);
      });
    }
  }

  window.app = {
    switchView,
    startDueReview() {
      state.flashcards.domainFilter = 'all';
      state.flashcards.typeFilter = 'all';
      state.flashcards.dueOnly = true;
      rebuildFlashcardQueue();
      switchView('flashcards');
    },
    launchMockExam(count = 25) {
      switchView('quiz');
      startQuiz({ mode: 'mock', domain: 'all', count: Number(count) || 25, gen: 'mixed' });
    },
    launchRapidFire() {
      switchView('quiz');
      startQuiz({ mode: 'rapid', domain: 'all', count: 25, gen: 'mixed' });
    },
    openDomainStudy(domainId) {
      state.study.selectedDomainId = domainId === 'appendices' ? 'appendices' : Number(domainId) || 1;
      state.study.activeTab = 'notes';
      switchView('study');
    },
    startDomainFlashcards(domainId) {
      state.flashcards.domainFilter = String(domainId);
      state.flashcards.typeFilter = 'all';
      state.flashcards.dueOnly = false;
      rebuildFlashcardQueue();
      switchView('flashcards');
    },
    startDomainQuiz(domainId) {
      switchView('quiz');
      startQuiz({ mode: 'standard', domain: String(domainId), count: 10, gen: 'mixed' });
    },
    openDrill(drillName) {
      if (['abbreviations', 'helplines', 'timeline'].includes(drillName)) {
        state.drills.activeDrill = drillName;
      }
      switchView('drills');
    },
    flipCard,
    gradeCard,
  };

  /* ========================================================================
   * 13. BOOTSTRAP
   * ====================================================================== */

  async function init() {
    try {
      await loadDatasets();
      await loadProgress();
      populateFilterDropdowns();
      rebuildFlashcardQueue();
      bindEvents();
      renderDashboard();
    } catch (err) {
      console.error(err);
      const dash = $('dashboardDomainGrid');
      if (dash) {
        dash.innerHTML = `<div class="panel"><strong>Error loading data:</strong> ${escapeHtml(
          err.message || String(err)
        )}</div>`;
      }
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

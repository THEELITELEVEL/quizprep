# Telecom Quiz Master — All-India Telecom Quiz Learning & Memorisation System

An offline, local-first interactive study, spaced-repetition, and mock-quiz platform built directly from the **All-India National-Level Quiz Competition on Telecom Sector in India (Information Booklet, Version 1.2)** for students of **Classes 9 to 12**.

---

## Competition Overview

The platform aligns with the official 4-round competition structure described in the Information Booklet (pp. 1–2):

| Round | Level | Details |
| --- | --- | --- |
| **Round 1** | School level (online) | Teams compete within their school; one team advances per school. |
| **Round 2** | State / UT level (online) | School winners compete within their State or Union Territory; one team advances per State/UT. |
| **Round 3** | Zonal level | State and UT teams compete zone-wise; **6 teams** are shortlisted (**1 February 2027**). |
| **Round 4** | National level (Grand Finale) | Shortlisted teams compete at **Dr. Ambedkar International Centre, New Delhi** (**2 February 2027**). |

---

## Verified Dataset Coverage

All content is compiled into structured JSON datasets covering all **12 study domains** plus **Appendix A** and **Appendix B**:

- **12 Study Domains** (Booklet pages 5–57):
  1. **01** — History of Telecommunications and Its Evolution (pp. 5–9)
  2. **02** — General Awareness about DoT and the Telecom Sector (pp. 10–15)
  3. **03** — Digital India and Telecom Infrastructure (pp. 16–20)
  4. **04** — Important National Initiatives and Achievements (pp. 21–23)
  5. **05** — Secure Usage of Mobile Devices and Mobile Applications (pp. 24–27)
  6. **06** — Consumer Protection and Cybersecurity (pp. 28–34)
  7. **07** — 5G and Next-Generation Telecommunications (pp. 35–38)
  8. **08** — Indigenous Technology and Manufacturing (pp. 39–42)
  9. **09** — BharatNet and Rural Connectivity (pp. 43–46)
  10. **10** — Research, Innovation and Emerging Technologies (pp. 47–49)
  11. **11** — Telecom Reforms and Spectrum Management (pp. 50–54)
  12. **12** — Satellite Communications and Connectivity (pp. 55–57)
- **109 Curated MCQs** (`data/questions.json`) grounded in the booklet (plus dynamically generated MCQs in the quiz engine).
- **377 SM-2 Flashcards** (`data/flashcards.json`) across 7 card types:
  - **86** Key Terms (Domains 1–12)
  - **61** Quick Revision points (Domains 1–12)
  - **29** Facts & Numbers cards
  - **39** Timeline Year cards
  - **13** Helpline & Short Code cards
  - **8** Official Portal cards
  - **141** Abbreviation cards (Appendix B)
- **141 Abbreviations** (Appendix B, `knowledge_base.json`)
- **39 Timeline Entries** spanning **1850–2030** (`knowledge_base.json`)
- **21 Helplines, Codes & Portals** (Appendix A, `knowledge_base.json`: **13** helplines, short codes, USSD/MMI codes, number series & fraud warnings + **8** official portals/apps)

---

## Quick Start

Requires **Python 3** (standard library only; no external `pip` packages needed) and any modern web browser.

### Option 1: 1-Click Launch on Windows

Double-click `start.bat` in the project root. This runs `python server.py`, starts the local server on `http://127.0.0.1:8765/`, and opens the app in your default browser.

### Option 2: Run via Python CLI (Windows / macOS / Linux)

```bash
python server.py
```

Available CLI flags for `server.py`:

| Flag | Default | Description |
| --- | --- | --- |
| `--host` | `127.0.0.1` | Host interface to bind the HTTP server |
| `--port` | `8765` | TCP port to listen on |
| `--no-browser` | `False` | Start the server without auto-opening a browser tab |

Example:

```bash
python server.py --host 127.0.0.1 --port 8080 --no-browser
```

### Option 3: Direct Offline Fallback (`file://`)

You can open `web/index.html` directly in your browser without starting `server.py`. `web/index.html` loads `web/bundle_data.js` (`window.__TELECOM_QUIZ_DATA__`), so the full knowledge base, 377 flashcards, 109 curated MCQs, and memory drills work completely offline. When opened via `file://`, progress automatically falls back to browser `localStorage`.

---

## Key Features

- **Dashboard**: Displays Overall Mastery %, Due For Review count, Quiz Accuracy, Study Streak (days), Total XP, a 12-Domain Mastery Map, Competition Structure (Rounds 1–4), Recent Quiz Attempts, and one-click launches for **Review Due Cards**, **25-Q Mock Quiz**, and **60s Rapid Fire**.
- **Interactive Study Booklet**: Browse all 12 domains (with Hindi titles and booklet page numbers) and Appendices across Notes & Callouts, Key Terms, and Quick Revision tabs. Includes an **Active Recall Blur** toggle to mask numbers, dates, codes, and key terms for self-testing.
- **Spaced Repetition Flashcards (SM-2)**: Filter by domain, card type, or **Due Only** queue. Supports 4-button SM-2 grading (Again / Hard / Good / Easy) and keyboard shortcuts (`Space` to flip, `1`–`4` to grade).
- **Active Recall Quiz & Mock Exam**:
  - **4 Modes**: Practice Quiz (immediate explanations), Mock Competition (timed round with end-of-quiz review), 60-Second Rapid Fire (numbers, dates & acronyms), and Tricky / High-Yield Only.
  - **Flexible Scope & Mix**: Filter by domain, choose `10`, `20`, `25`, or `50` questions, and select Curated Booklet MCQs, Auto-Generated Drills (141 abbreviations, 39 dates, 21 codes/portals), or Mixed.
- **High-Yield Memory Drills**: Dedicated practice modes for **Appendix B Abbreviations (141)**, **Appendix A Helplines & Portals (21)**, and **Timeline (1850–2030)**.
- **Instant Booklet Search**: Search terms, years, numbers, sections, portals, or codes (e.g., `1995`, `5Gi`, `Chakshu`, `66A`, `NavIC`, `700 MHz`, `*#07#`, `CANI`, `TTDF`) across all 12 domains, appendices, and MCQs.
- **JSON Progress Persistence**: When running via `server.py`, your SRS schedule, quiz history, masked domains, daily streak, and total XP are atomically saved to `data/user_progress.json` via the local HTTP API (`GET /api/progress`, `POST /api/progress`, `POST /api/progress/reset`, plus `GET /api/health`), with a **Reset Progress** control in the sidebar.

---

## Project Structure

```text
TelecomQuizMaster/
├── server.py                         # Local HTTP server + JSON progress API
├── start.bat                         # Windows 1-click launcher
├── README.md                         # Project documentation
├── data/
│   ├── knowledge_base.json           # 12 domains, timeline, helplines/codes, portals, abbreviations
│   ├── questions.json                # 109 curated booklet MCQs
│   ├── flashcards.json               # 377 SM-2 flashcards
│   └── user_progress.json            # Created at runtime by server.py for progress persistence
├── scripts/
│   ├── build_kb.py                   # Builds data/knowledge_base.json
│   └── build_questions_and_cards.py  # Builds data/questions.json, data/flashcards.json, web/bundle_data.js
└── web/
    ├── index.html                    # Single-page application shell
    ├── styles.css                    # Application styles
    ├── app.js                        # Client-side application logic
    └── bundle_data.js                # Standalone JS data bundle for offline file:// fallback
```

---

## Regenerating Datasets

If you edit content in `scripts/build_kb.py` or `scripts/build_questions_and_cards.py`, regenerate the JSON datasets and the offline browser bundle in two steps from the project root:

```bash
python scripts/build_kb.py
python scripts/build_questions_and_cards.py
```

1. `scripts/build_kb.py` writes `data/knowledge_base.json`.
2. `scripts/build_questions_and_cards.py` reads `data/knowledge_base.json` and regenerates `data/questions.json`, `data/flashcards.json`, and `web/bundle_data.js`.

# STRATEGY — Manual Sobre el Despertar

**Last updated:** 2026-05-09
**Author:** Rashid Azarang (with Claude as drafting partner)
**Status:** Phase 1 (scaffolding) — complete

---

## Why This Document Exists

This is the strategic spine of the project. If you come back in six months
and forget where things stand, read this first.

The book exists. The manuscript is split into chapters. What remains is
editorial polish, image production, and site integration.

---

## The Four Locked Decisions

These decisions were made on 2026-05-09 and frame everything downstream.
Reopen any of them only if a real new constraint appears.

| # | Decision | Choice | Why |
|---|----------|--------|-----|
| 1 | Repo home | Standalone repo `manual-sobre-el-despertar` | The book is a coherent body of work and deserves its own lifecycle, history, and PR cadence. Mixing it into the website repo would couple book editing to web deploys. |
| 2 | Site display | Dedicated `/libro/manual-despertar` route with book chrome | A book reads differently from blog posts — it has order, parts, prev/next, reading position. Treating it as a series of blog posts loses that. |
| 3 | Editorial scope | Copy + structural review | Light copy edit alone leaves structural weak points. Full developmental edit risks muting Rashid's voice. The middle path keeps the voice and tightens the book. |
| 4 | Image program | ~22 assets — cover, 3 part openers, 17 chapter openers, author photo | Standard book program: enough visual texture for a quality printed/online artifact without overwhelming a contemplative text. |

---

## Phase Plan

### Phase 1 — Scaffolding ✅ DONE (2026-05-09)

- [x] Create standalone repo at `~/Desktop/manual-sobre-el-despertar`
- [x] Split monolithic Notion export into 24 per-chapter files with YAML frontmatter
- [x] Write README.md, STRATEGY.md, EDITORIAL.md, IMAGE-BRIEF.md, SITE-INTEGRATION.md
- [x] git init, initial commit (genesis snapshot)

### Phase 2 — Editorial passes (next)

Each pass is a branch + PR cycle. Don't bundle them.

- [ ] **Pass A — Copy edit (per chapter, can be parallelized)**
  - Spelling, punctuation, accent marks, consistent dash/em-dash usage
  - Common Notion-export artifacts (extra blank lines, smart-quote inconsistency, broken aside blocks)
  - Bump frontmatter `editorial_pass: copy` when a chapter passes
  - Tooling option: a mentu sequence per chapter that flags issues for human review
- [ ] **Pass B — Structural review (whole-book)**
  - Read the full manuscript end-to-end
  - Decide: chapter order final? Any chapter to cut? Any to add?
  - Check voice consistency across the three parts
  - Sharpen weak openings and closings
  - Bump `editorial_pass: structural`
- [ ] **Pass C — Polish (per chapter)**
  - Identify pull quotes per chapter
  - Mark image insertion points
  - Final read-aloud test (the prose is rhythmic; it should breathe well)
  - Bump `editorial_pass: polish`, then `done` when ready

### Phase 3 — Image production (parallel with Phase 2)

See `docs/IMAGE-BRIEF.md` for visual language.

- [ ] Lock visual style on a reference set (3 sample chapter openers + cover concept)
- [ ] Generate 17 chapter openers in batch using locked style
- [ ] Generate 3 part openers
- [ ] Cover (front + back + spine if print)
- [ ] Author photo (existing or new shoot)
- [ ] Final assets land in `images/` at locked filenames

### Phase 4 — Site integration

See `docs/SITE-INTEGRATION.md` for the full spec.

- [ ] Build `/libro/manual-despertar` route in `rashidazarang.com`
- [ ] Reader UI: TOC sidebar, prev/next nav, reading progress, breath-typography
- [ ] Sync mechanism (git submodule OR build-time copy from this repo to `rashidazarang-site/blog-libro/`)
- [ ] Update `app/page.tsx` and homepage to surface the book
- [ ] Add to `/api/context` so agents can discover the book

### Phase 5 — Distribution (optional, post-launch)

- [ ] PDF build (pandoc + LaTeX, or a typography-aware tool)
- [ ] EPUB build (pandoc)
- [ ] Print-on-demand setup (KDP, Lulu, or Blurb) — only if Rashid wants physical
- [ ] ISBN — only if going to retail channels

---

## Dependencies & Order

```
Phase 1 (scaffolding) ──┐
                        ├─→ Phase 2 (editorial) ─┐
                        │                        ├─→ Phase 4 (site integration) ─→ Launch
                        ├─→ Phase 3 (images) ────┘
                        │
                        └─→ Phase 5 (distribution) — independent, can run any time
```

Phase 2 and Phase 3 are independent and should run in parallel.
Phase 4 cannot launch until Phases 2 and 3 produce ready content.

---

## What's Out of Scope (For Now)

- **English translation.** The book is Spanish-only. The site supports
  EN↔ES via `cross_language_slug`, so translation can land later as a
  parallel manuscript without restructuring.
- **Audio book.** The prose is written for the ear, so this is a natural
  next step — but separate scope.
- **Companion essays / supplementary material.** Don't expand the book.
- **Marketing site.** A simple landing on `/libro/manual-despertar` is
  sufficient. No separate marketing domain.

---

## Risks & Watch-outs

| Risk | Likelihood | Mitigation |
|------|------------|------------|
| Editorial drift — voice gets muted by overediting | Medium | Pass B reviewer reads the original Notion export side-by-side; keep changes minimal |
| Image style inconsistency across 17 chapter openers | High if not locked | Lock style on first 3 samples, then batch-generate using identical prompt template |
| Site integration delays release | Medium | Phase 4 should not block — if `/libro` route slows down, ship as PDF first |
| Notion source diverges from this repo | Low (we own the canonical here now) | The Notion page is now a snapshot; do not re-import without explicit rationale |
| Agradecimientos and Sobre el Autor never get written | High | Add to a "must-write before launch" gate in EDITORIAL.md |

---

## Decision Log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-05-09 | Standalone repo, not subdirectory | Clean separation of book lifecycle from website lifecycle |
| 2026-05-09 | Dedicated `/libro` route, not blog series | Books read differently than blog posts; book chrome matters |
| 2026-05-09 | Copy + structural edit, not full developmental | Voice preservation is the priority; structural pass catches the major weaknesses |
| 2026-05-09 | 22-asset image program | Standard book illustration density; consistent visual identity |

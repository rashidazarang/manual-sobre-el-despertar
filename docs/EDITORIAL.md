# EDITORIAL — Style Guide & Workflow

**Last updated:** 2026-05-09
**Scope:** the copy + structural edit pass on *Manual Sobre el Despertar*

---

## Voice & Register — DO NOT BREAK THESE

This book has a distinct voice. Editorial work must sharpen it, never
flatten it. Before you change anything, read the chapter aloud first. If
the change makes it sound less like Rashid speaking, revert.

The voice is:
- **Spoken, rhythmic, breath-paced.** Sentences are short. Paragraphs are
  short. Many one-line paragraphs. The text is built for reading aloud.
- **Direct second person (`tú`).** Every chapter speaks to one reader.
  Never break frame to "the reader" or "people." Always `tú`.
- **Plain words over formal vocabulary.** "No es complicado" beats "no
  resulta complejo." The book teaches by being clear, not by sounding
  philosophical.
- **No bullet lists.** This is a book, not a slide deck. If you find
  yourself wanting to bulletize, instead break into one-line paragraphs.
- **Repetition is intentional.** When the same phrase recurs (e.g.,
  "ya eres suficiente"), don't trim it as redundant — it's a refrain.
- **Em-dash and `---` separators are load-bearing.** They give the prose
  its breath. Don't replace them with commas or paragraph breaks.

If a passage feels weak, the cure is almost always *cut*, not *rewrite*.

---

## Pass A — Copy Edit

Per chapter. Independent. Can be parallelized across editors or mentu
sequences.

### Copy edit checklist

- [ ] Spelling (run a Spanish spellcheck — `aspell` or similar)
- [ ] Accent marks consistent (`más` not `mas` when "more"; `sí` not `si` when "yes")
- [ ] Smart quotes consistent (`""` not `""` mixed)
- [ ] Em-dashes use the same character throughout (`—` U+2014, not `--`)
- [ ] Notion-export artifacts removed:
  - `> ` blockquotes that ended with a stray `>` line
  - `<aside>` blocks rendered correctly (currently raw HTML — decide: keep, convert to blockquote, or strip)
  - Extra blank lines (no more than one between paragraphs)
  - Page-anchor IDs in URLs
- [ ] No double spaces
- [ ] No trailing whitespace
- [ ] Frontmatter `editorial_pass` bumped from `none` → `copy` when complete

### Common Notion artifacts to clean

The original Notion export drops a few patterns this pass should normalize:

```markdown
> *Una cita en cursiva
> Multilínea*
>             ← stray `>` with whitespace, drop this line
```

```html
<aside>
**Texto destacado**
</aside>
```

The `<aside>` blocks appear at the top of the book. Decide once: render
as blockquotes (`> **Texto destacado**`) for cleaner Markdown, or keep
HTML and let the site renderer handle them. Recommendation: convert to
blockquote — it survives any rendering pipeline.

### Tooling

A mentu sequence per chapter can pre-flag these issues for human review:

```yaml
# .mentu/recipes/copy-edit-chapter.yml (planned)
steps:
  - name: lint-spanish
    type: claude
    model: claude-haiku-4-5-20251001
    prompt: |
      Read this chapter. Identify:
      - Misspellings or missing accent marks (Spanish)
      - Notion export artifacts (stray `>`, `<aside>`, double blank lines)
      - Inconsistent smart-quote usage
      - Em-dash inconsistency
      Return a numbered list. Do NOT rewrite the prose. Only flag.
```

Human reviewer accepts or rejects each flag. Voice changes never go
through automation.

---

## Pass B — Structural Review

Whole book. One reviewer (ideally Rashid). Read end-to-end, take notes,
then make decisions.

### Structural checklist

- [ ] **Order.** Does each chapter build on the last? Are there chapters
  that should swap positions? Should any be moved between parts?
- [ ] **Cuts.** Any chapters that feel weaker than the others? Could the
  book be 15 chapters instead of 17?
- [ ] **Additions.** Any concepts missing? The TOC promises:
  - `Agradecimientos` — needs to be drafted (1-2 pages)
  - `Sobre el Autor` — needs to be drafted (1 page)
- [ ] **Voice consistency.** Does Part III sound like Part I? If a chapter
  drifts in register (more academic, more casual), flag it.
- [ ] **Openings.** Does each chapter open with a hook that makes you
  want to keep reading? Many essays now open with "Hay una tensión..."
  or "Déjame decirte..." — variety check.
- [ ] **Closings.** Each chapter should close with something that lands.
  Currently most do — flag the ones that trail off.
- [ ] **Proverbs at chapter starts.** Are they all working? Some feel
  inevitable, some feel forced. Flag the weak ones.
- [ ] **Cross-references.** When chapter X mentions chapter Y's concept,
  are those references stable across edits?
- [ ] Frontmatter `editorial_pass` bumped to `structural` per chapter

### Scope discipline

The choice was *copy + structural*, not full developmental. That means:
- ✅ Cutting a paragraph that doesn't earn its place
- ✅ Reordering chapters
- ✅ Suggesting a missing chapter (then writing it as a new file)
- ❌ Rewriting whole sections in different voice
- ❌ Adding new arguments or counterarguments
- ❌ "Sharpening" by replacing Rashid's plain words with literary ones

If you find yourself wanting to do (❌) work, stop and write a note
instead. The book is the book.

---

## Pass C — Polish

Per chapter, after structural pass. The lightest pass.

### Polish checklist

- [ ] Identify 1-3 pull quotes per chapter (for site display + image overlays)
  - Pull quotes should be ≤ 2 sentences, self-contained, repeatable on social
  - Mark in chapter file with HTML comment: `<!-- pullquote -->`
- [ ] Mark image insertion points (where the chapter opener image goes,
  where any inline image lands)
- [ ] Final read-aloud test — does it breathe?
- [ ] Final scan for orphaned `---` (separator with no content above or below)
- [ ] Frontmatter: `editorial_pass: polish` then `done`, `status: ready`

### Pull quote format (in-chapter)

```markdown
<!-- pullquote start -->
Vivir despierto es más difícil que vivir dormido. Pero también es más real.
<!-- pullquote end -->
```

The site renderer can extract these for display in the reading experience
and for sharing.

---

## Per-Chapter Status Tracking

After each pass, update the chapter's frontmatter:

```yaml
editorial_pass: copy        # Pass A done
# editorial_pass: structural # Pass B done
# editorial_pass: polish    # Pass C done
# editorial_pass: done      # ready for /libro public route
status: draft               # → ready when editorial_pass=done
```

Aggregate progress:

```bash
grep -h "^editorial_pass:" manuscript/**/*.md | sort | uniq -c
```

---

## Pre-Launch Gate

Before any chapter goes live on `/libro/manual-despertar` (public, indexed):

- [ ] All 24 manuscript files at `editorial_pass: done`
- [ ] Agradecimientos drafted and edited
- [ ] Sobre el Autor drafted and edited
- [ ] Cover image final
- [ ] All 22 images final and named per IMAGE-BRIEF.md
- [ ] Site `/libro` route renders all chapters without errors
- [ ] Read-aloud spot check on 3 random chapters

Until this gate passes, the route is `noindex` and shared by direct URL only.

---

## Backlog (concrete writing tasks)

| Priority | Task | Notes |
|----------|------|-------|
| P0 | Draft Agradecimientos | 1-2 pages, named acknowledgments |
| P0 | Draft Sobre el Autor | 1 page bio in book voice |
| P1 | Decide on `<aside>` rendering | Convert to blockquote (recommended) or keep HTML |
| P1 | Cross-reference audit | Make sure chapter mentions are accurate |
| P2 | Title sharpening review | Current titles are good; check for any that undersell |
| P3 | Subtitle finalize | Currently "Ensayos Sobre La Arquitectura De Una Vida Consciente" — strong, keep unless better lands |

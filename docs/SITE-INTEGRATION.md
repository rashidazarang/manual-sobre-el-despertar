# SITE-INTEGRATION — `/libro/manual-despertar` on rashidazarang.com

**Last updated:** 2026-05-09
**Target site:** rashidazarang.com (Next.js 16.2.4 App Router on Vercel)
**Site repo:** `https://github.com/rashidazarang/rashidazarang.git`
**Local dev:** `/tmp/rashidazarang-site/`

---

## Goal

Render *Manual Sobre el Despertar* on `rashidazarang.com` as a dedicated
book reading experience — distinct from `/blog`, with proper book chrome
(TOC, prev/next, reading progress, breath-typography).

---

## Why a Dedicated Route, Not the Blog

The site already has a strong blog architecture (`/c/[slug]`, Notion sync,
agent-facing APIs). Reusing it for the book would be the lazy path. But
a book reads differently than a collection of essays:

| Blog post | Book chapter |
|-----------|--------------|
| Standalone, no order | Ordered, reads as a sequence |
| One title in a flat list | Title within Part X within Book |
| No navigation between posts | Prev/next chapter is core UX |
| Read once | Returned to over time |
| Discovered via search | Discovered via TOC |

The book wants its own typographic language too — wider line measure,
quieter type, more breath. Mixing it into blog templates would compromise
the reading.

---

## Routes

```
/libro/manual-despertar               Book home: cover, TOC, intro
/libro/manual-despertar/[slug]        Chapter reader
/libro/manual-despertar/descargar     PDF/EPUB downloads (Phase 5)
/api/libros                           Machine-readable book index (agents)
/api/libros/manual-despertar          Machine-readable book metadata + TOC
```

The `/libro` namespace leaves room for future books without restructuring.

---

## Sync Mechanism

The book repo (`manual-sobre-el-despertar`) is the canonical source.
The site needs to read from it. Three options, in order of recommendation:

### Option A — Build-time copy (RECOMMENDED for Phase 4)

A script in the site repo's build pipeline:
1. Clones or pulls `manual-sobre-el-despertar` into `.book-source/` (gitignored)
2. Copies `manuscript/**/*.md` to `book/manual-despertar/*.md` in the site repo
3. Runs frontmatter normalization to fit the site's expected schema
4. Next.js builds with the copied files as static content

```bash
# scripts/sync-libro.sh in rashidazarang-site
git clone --depth 1 git@github.com:rashidazarang/manual-sobre-el-despertar.git .book-source
node scripts/copy-libro.js .book-source/manuscript ./book/manual-despertar
```

Pros: zero runtime dependency, simple, predictable, deploys are atomic
Cons: must redeploy site to publish a chapter edit

### Option B — Git submodule

`manual-sobre-el-despertar` lives as a submodule under `book/manual-despertar/`
in the site repo. Build reads directly from the submodule.

Pros: explicit version pinning of book in site
Cons: submodules are a known pain point for collaborators

### Option C — Webhook + dynamic fetch

Like the existing Notion webhook pattern. Book repo posts a webhook on
push, site re-builds.

Pros: same pattern as the rest of the content
Cons: heavier infra, the book changes infrequently — overkill

**Pick A.** It matches the book's slow cadence (you don't push chapter
edits every hour). Sync runs on `git push` to the book repo via a small
GitHub Action that triggers a Vercel rebuild.

---

## Frontmatter → Site Schema Mapping

Book frontmatter (this repo) maps to site post fields like this:

| Book field | Site field | Notes |
|------------|------------|-------|
| `title` | `meta.title` | Direct |
| `slug` | `path` (with prefix `libro/manual-despertar/`) | Namespaced |
| `language: es` | `meta.language: es` | Direct |
| `book: manual-sobre-el-despertar` | `meta.book` (new field) | Identifies as part of a book |
| `section`, `part_number`, `chapter_number`, `order` | `meta.book_section`, `book_part`, `book_chapter`, `book_order` | New fields for ordering |
| `editorial_pass: done` | `meta.status: Published` | Only `done` chapters render publicly |
| `status: ready` | `meta.privacy: public` | When `editorial_pass: done` AND `status: ready` |

The site's `lib/types.ts` needs a small extension to carry the book fields,
but the existing `PostFrontmatter` interface absorbs them cleanly.

---

## Book Chrome — UX Spec

### `/libro/manual-despertar` (book home)

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│              [ COVER IMAGE — 600×900 ]              │
│                                                     │
│          Manual Sobre el Despertar                  │
│   Ensayos Sobre La Arquitectura De Una Vida         │
│                  Consciente                         │
│                                                     │
│              por Rashid Azarang                     │
│                                                     │
│         [ Empezar a leer ]   [ Descargar PDF ]      │
│                                                     │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Notas del Autor                                    │
│  Introducción                                       │
│  Cómo Usar Este Libro                               │
│                                                     │
│  Parte I — Despertar                                │
│   1. Sobre Despertar                                │
│   2. Sobre Construirte Para Poder Construir...      │
│   ...                                               │
│                                                     │
│  Parte II — Integración Interna                     │
│   ...                                               │
│                                                     │
│  Parte III — Integración Relacional                 │
│   ...                                               │
│                                                     │
│  Epílogo                                            │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### `/libro/manual-despertar/[slug]` (chapter reader)

Two-column layout on desktop, stacked on mobile.

```
┌──────────────────┬──────────────────────────────────┐
│  TOC SIDEBAR     │  CHAPTER READING AREA            │
│  (sticky)        │                                  │
│                  │  [ chapter opener image ]        │
│  ▸ Notas del...  │                                  │
│  ▸ Introducción  │  Parte I — Despertar             │
│  ▸ Cómo Usar     │  Capítulo 1                      │
│                  │                                  │
│  PARTE I         │  Sobre Despertar                 │
│  ▸ 1. Despertar▸ │  ─────────────                   │
│    2. Construirte│                                  │
│    3. Ligereza   │  > Despertar duele menos que     │
│    4. Crecimiento│  > vivir dormido toda la vida.   │
│    5. Capacidad  │                                  │
│                  │  Hay un momento en la vida...    │
│  PARTE II        │                                  │
│    ...           │  [chapter prose, wide measure]   │
│                  │                                  │
│  PARTE III       │  ───────                         │
│    ...           │                                  │
│                  │  ← Cómo Usar    Construirte →    │
│  ▸ Epílogo       │                                  │
│                  │                                  │
└──────────────────┴──────────────────────────────────┘
```

### Typography rules for the reader

- Body type: serif (e.g., Lora, Crimson, EB Garamond, or Iowan)
- Type size: 19-21px on desktop, 17-18px on mobile
- Line height: 1.7-1.8 (more breath than the blog)
- Line measure: 60-70 characters max
- Paragraph spacing: 1em (single-line paragraphs are part of the rhythm)
- Block quotes (proverbs): italic, slightly larger, indented, no border
- `---` separators: render as small centered ornament (e.g., `· · ·` or `❦`),
  not full hr lines
- Pull quotes (`<!-- pullquote -->` blocks): rendered as drop-quotes,
  larger, italic, in margins on desktop

### Reading progress

- Sticky progress bar at top showing % through current chapter
- "Continuar leyendo" CTA on book home shows last-read chapter
  (use localStorage; no auth needed)

### Prev/next nav

- At bottom of every chapter
- Names the next chapter, not just "Next"
- Wraps around: chapter 17 → Epílogo → book home

---

## Agent-Facing Surfaces (extends existing pattern)

The site already has `/api/context`, `/api/posts`, `/llms.txt`. The book
adds parallel surfaces.

### `GET /api/libros`

Lists all books on the site. For now: just this one.

```json
{
  "schema": "books-index/v1",
  "total": 1,
  "books": [
    {
      "slug": "manual-sobre-el-despertar",
      "title": "Manual Sobre el Despertar",
      "subtitle": "Ensayos Sobre La Arquitectura De Una Vida Consciente",
      "author": "Rashid Azarang",
      "language": "es",
      "url": "https://rashidazarang.com/libro/manual-despertar",
      "chapters": 17,
      "status": "published"
    }
  ]
}
```

### `GET /api/libros/manual-despertar`

Full TOC + per-chapter metadata.

```json
{
  "schema": "book/v1",
  "slug": "manual-sobre-el-despertar",
  "title": "Manual Sobre el Despertar",
  "language": "es",
  "parts": [
    {
      "number": 1,
      "title": "Despertar — Construyendo Tu Centro",
      "intro_url": "...",
      "chapters": [
        { "number": 1, "slug": "sobre-despertar", "title": "Sobre Despertar", "url": "..." },
        ...
      ]
    },
    ...
  ]
}
```

### `/llms.txt` extension

Add a "Books" section pointing agents to the book and its API surface.

---

## Homepage Surfacing

On `rashidazarang.com` home, add a single card:

```
┌────────────────────────────────────────┐
│  [cover thumb]  Manual Sobre el        │
│                 Despertar              │
│                                        │
│                 17 ensayos sobre vivir │
│                 conscientemente.       │
│                                        │
│                 [ Empezar a leer → ]   │
└────────────────────────────────────────┘
```

Place it above the featured posts grid so the book has primacy when people
land on the site for the first time.

---

## Build Steps for Phase 4

1. **Add namespace to site repo:** create `app/libro/[bookSlug]/page.tsx`
   and `app/libro/[bookSlug]/[chapterSlug]/page.tsx`
2. **Add data layer:** `lib/books.ts` with `getBookBySlug()`,
   `getChapterBySlug(book, chapter)`, `getAllChapters(book)`
3. **Create reader components:** `<BookReader>`, `<BookTOC>`, `<ChapterNav>`,
   `<ProgressBar>` under `app/libro/_components/`
4. **Wire the sync script:** `scripts/sync-libro.sh` + GitHub Action in the
   book repo
5. **Add agent endpoints:** `app/api/libros/route.ts`, `app/api/libros/[slug]/route.ts`
6. **Update `/llms.txt` route** to reference books
7. **Add homepage card** to `app/page.tsx`
8. **Lighthouse pass + read-aloud spot check** before unhiding the route
9. **Set `noindex` initially** — flip to indexed only after EDITORIAL.md
   pre-launch gate passes

---

## Open Questions for Rashid

These don't block scaffolding but need answers before Phase 4 ships:

1. **Free reading vs gated download?** Web reading is free. Should the
   PDF/EPUB also be free, or a paid download (lead capture or paid)?
2. **Comments / responses?** Should chapters support reader comments?
   (Recommendation: no — protects the contemplative tone.)
3. **Spanish-only at launch?** The site supports EN↔ES. Lock that this
   book launches Spanish-only and translation is a future project.
4. **Newsletter integration?** Should a "join the list to know about future
   books" CTA live on the book home?
5. **Print edition?** Influences cover spec (back cover + spine sized for
   print). Recommendation: skip print for v1, add later if demand exists.

# Manual Sobre el Despertar

**Ensayos Sobre La Arquitectura De Una Vida Consciente**
**Integrando Mente, Cuerpo, Oscuridad, Luz**

By Rashid Azarang · Spanish · 17 chapters across 3 parts · ~50,000 words

---

## What This Repo Is

The canonical source for *Manual Sobre el Despertar* — a 17-chapter book of
philosophical essays on living consciously, holding paradoxes, and building a
life that is genuinely your own.

This repo holds:
- **The manuscript** — one Markdown file per chapter, with YAML frontmatter
- **Editorial guidance** — style guide, pass-by-pass workflow, known gaps
- **Image program** — cover, part openers, chapter openers, author photo
- **Build artifacts** — PDF/EPUB exports for distribution
- **Site integration spec** — how this book lands at `/libro/manual-despertar`
  on [rashidazarang.com](https://rashidazarang.com)

---

## Repo Layout

```
.
├── manuscript/                 24 markdown files — the book itself
│   ├── 00-frontmatter/         notas, introducción, cómo usar
│   ├── parte-1-despertar/      Part I: 5 chapters + intro
│   ├── parte-2-integracion-interna/   Part II: 7 chapters + intro
│   ├── parte-3-integracion-relacional/ Part III: 5 chapters + intro
│   └── 99-back/                epílogo (agradecimientos + sobre-el-autor TBD)
├── images/
│   ├── cover/                  book cover (front, back, spine)
│   ├── parts/                  3 part openers
│   ├── chapters/               17 chapter openers
│   ├── author/                 author photo
│   └── sources/                Figma/PSD originals
├── design/                     visual style references, palette, typography
├── exports/                    pdf/epub/print builds
├── docs/
│   ├── STRATEGY.md             the four locked decisions + phase plan
│   ├── EDITORIAL.md            style guide and 3-pass editorial workflow
│   ├── IMAGE-BRIEF.md          visual language for the 22-asset program
│   └── SITE-INTEGRATION.md     /libro route spec for rashidazarang.com
└── scripts/
    └── split-source.py         one-shot importer from Notion export
```

---

## Manuscript Status

| Section | Files | Editorial pass |
|---------|-------|----------------|
| Frontmatter | 3 | none — needs copy edit |
| Parte I (Despertar) | 6 (5 chapters + intro) | none |
| Parte II (Integración Interna) | 8 (7 chapters + intro) | none |
| Parte III (Integración Relacional) | 6 (5 chapters + intro) | none |
| Back | 1 (epílogo) | none |
| **Total** | **24 files** | **none** |

**Known gaps** (TOC promises content that does not yet exist):
- `Agradecimientos` — to be drafted
- `Sobre el Autor` — to be drafted

See `docs/EDITORIAL.md` for the full backlog.

---

## Frontmatter Schema

Every chapter file starts with YAML frontmatter:

```yaml
---
title: Sobre Despertar
slug: sobre-despertar
section: parte-1-despertar       # frontmatter | parte-1-despertar | parte-2-integracion-interna | parte-3-integracion-relacional | back
part_number: 1                   # 1 | 2 | 3 (omitted for frontmatter/back)
part_title: "Despertar — Construyendo Tu Centro"  # only on part intros
chapter_number: 1                # 1..17 (omitted for intros and frontmatter)
order: 1                         # display order within section
language: es
book: manual-sobre-el-despertar
status: draft                    # draft | ready | published
editorial_pass: none             # none | copy | structural | polish | done
---
```

The site reads these fields when rendering `/libro/manual-despertar/<slug>`.

---

## Working in This Repo

```bash
# Local preview (PDF builds via pandoc once we wire the build)
make pdf            # not yet implemented — see docs/STRATEGY.md Phase 4

# Validate frontmatter consistency
python3 scripts/verify-frontmatter.py    # planned

# Re-split from Notion export — DESTRUCTIVE, do not run after editorial work
python3 scripts/split-source.py /path/to/export.md
```

---

## Editorial Workflow

Three passes, each as its own branch + PR:

1. **Copy edit** — typos, punctuation, formatting consistency
2. **Structural review** — chapter ordering, voice consistency, cuts/expansions
3. **Polish** — pull quotes, section breaks, image placement

After a chapter passes a stage, bump `editorial_pass` in its frontmatter
(`none → copy → structural → polish → done`). The `done` state means the
chapter is ready for the public `/libro` route.

See `docs/EDITORIAL.md` for the full style guide.

---

## License & Attribution

Manuscript © Rashid Azarang. All rights reserved.

Images, cover, and visual identity © Rashid Azarang.

This repo is private until the public release. Do not redistribute the
manuscript or images.

# IMAGE-BRIEF — Visual Language for Manual Sobre el Despertar

**Last updated:** 2026-05-09
**Total assets:** 22 (cover + 3 part openers + 17 chapter openers + author photo)

---

## Visual Premise

The book's central tension is **luz y oscuridad** — light and darkness held
together. Awakening, paradox, integration. The visual language must carry
that tension without literalizing it.

The book is contemplative, not decorative. Images should slow the reader
down, not speed them through. They are doors into the chapter, not labels
on it.

---

## Style Lock

Lock the style on **3 sample chapter openers + cover concept** before
generating the rest. If style is not locked, the 17 chapter images will
drift into 17 different aesthetics and the book will look incoherent.

### Recommended visual style

**Primary direction — Chiaroscuro with negative space**
- Strong contrast between light and shadow
- Single subject or motif per image
- Deep blacks, warm whites, no full-saturation color
- Painterly or charcoal/etching feel — never photo-real, never illustration-flat
- Generous negative space (the eye should rest)
- Aspect ratio per asset type (see below)

**Reference moodboard (gather before generating):**
- Caravaggio (chiaroscuro)
- Käthe Kollwitz (charcoal, restraint)
- Hiroshi Sugimoto (long-exposure stillness)
- Mark Rothko early figurative work (color fields, mood)
- Goya's *Los Caprichos* (dark contemplation)

Avoid:
- AI-default "fantasy" aesthetics (glowing, hyperreal, ornate)
- Stock photography (people meditating on beaches)
- Geometric abstract (this is a contemplative book, not a tech essay)
- Bright color palettes
- Anything that looks "spiritual" in the new-age sense

### Color palette

Lock these hexes once chosen:

```
Negro profundo     #0A0A0A
Carbón             #1F1F1F
Tierra oscura      #2D2418
Crema cálida       #F4ECD8
Marfil             #F8F4E8
Acento (rojo bermellón profundo, usar mínimamente) #6E1F0E
```

The accent color is a single point of warmth. Use it sparingly across
the program — maybe once per part-opener, maybe in the cover. Not in
every chapter opener.

---

## Per-Asset Spec

### 1. Cover (3 surfaces if print)

| Surface | File | Size | Notes |
|---------|------|------|-------|
| Front cover | `images/cover/front.png` | 2400×3600 (2:3) | Title + subtitle + author. Hero image. |
| Back cover | `images/cover/back.png` | 2400×3600 (2:3) | Pull quote, author bio summary, ISBN if applicable |
| Spine | `images/cover/spine.png` | 240×3600 (1:15) | Title + author, vertical |
| Web cover | `images/cover/web.png` | 1200×1800 (2:3) | Lighter file for site |
| Web cover (small) | `images/cover/web-thumb.png` | 600×900 | For lists, social cards |

**Front cover concept** (single direction to lock first):
- Single figure or symbolic object emerging from shadow
- Title in serif or humanist sans, hand-set feel
- Subtitle smaller, italic
- Author name at bottom, small caps
- Vast negative space at top — the title sits low

### 2. Part openers (3)

| File | Part | Theme |
|------|------|-------|
| `images/parts/01-despertar.png` | I — Despertar | Threshold, dawn light, single figure looking out |
| `images/parts/02-integracion-interna.png` | II — Integración Interna | Two halves meeting, mirror, Janus motif |
| `images/parts/03-integracion-relacional.png` | III — Integración Relacional | Two figures in dialogue without merging |

**Spec:** 1600×900 (16:9), darker than chapter openers, no text (text added
in site renderer or print layout)

### 3. Chapter openers (17)

One per chapter. Each opener carries the chapter's central tension visually.

| # | Chapter | Visual concept (starting point) |
|---|---------|---------------------------------|
| 1 | Sobre Despertar | Eye opening / first light through window |
| 2 | Sobre Construirte Para Poder Construir Con Otros | Foundation stone, single block |
| 3 | Sobre La Ligereza Necesaria | Feather, hand releasing, breath |
| 4 | Sobre El Crecimiento Que Solo Pasa En La Oscuridad | Roots in soil, seed underground |
| 5 | Sobre Capacidad Negativa | Empty vessel, open hand, fog |
| 6 | Sobre Vivir Entre el Ideal y lo Real | Statue and shadow, two faces |
| 7 | Sobre Vivir Entre Ser y Devenir | River and stone, water flowing past |
| 8 | Sobre Vivir Entre Ambición y Contentamiento | Climbing figure looking back at the valley |
| 9 | Sobre Ver Completitud Donde Parece Haber Falta | Cracked vessel with gold (kintsugi feel) |
| 10 | Sobre Vivir Entre Instinto y Civilización | Wolf and cathedral, parallel silhouettes |
| 11 | Sobre Relacionarte Con Tu Luz Sin Perderte En Ella | Single candle, hand cupping flame |
| 12 | Sobre Discernir Entre Hacer y Permitir | Open palm vs closed fist, paired |
| 13 | Sobre Vivir Entre Dar y Recibir | Two hands, one giving one receiving, mirrored |
| 14 | Sobre Dar Según Lo Que El Otro Puede Recibir | Cup and hand, attentive pour |
| 15 | Sobre Vivir Entre Solitud y Comunidad | Single figure in distance, group in shadow |
| 16 | Sobre Vivir Entre Raíces y Alas | Tree with bird leaving, roots and sky |
| 17 | Sobre Vivir Entre Estructura y Fluidez | River in stone channel, water and form |

**Spec:** 1200×800 (3:2), readable at small sizes, consistent crop.

### 4. Author photo

| File | Size | Notes |
|------|------|-------|
| `images/author/portrait.png` | 1200×1200 (1:1) | Headshot or shoulder-up. Same chiaroscuro feel. Black background, single light source. |
| `images/author/portrait-square.png` | 600×600 | Web variant |

If using an existing photo, edit to match the program's chiaroscuro palette
(desaturate, deepen blacks, warm the whites). Don't shoot fresh unless the
existing photos don't fit the visual language.

---

## File Naming & Storage

```
images/
├── cover/
│   ├── front.png
│   ├── back.png
│   ├── spine.png
│   ├── web.png
│   └── web-thumb.png
├── parts/
│   ├── 01-despertar.png
│   ├── 02-integracion-interna.png
│   └── 03-integracion-relacional.png
├── chapters/
│   ├── 01-sobre-despertar.png
│   ├── 02-sobre-construirte.png       # short slugs OK in image filenames
│   ├── 03-sobre-la-ligereza.png
│   ├── ...
│   └── 17-sobre-estructura-y-fluidez.png
├── author/
│   ├── portrait.png
│   └── portrait-square.png
└── sources/
    ├── cover-front.psd      # Figma exports or Photoshop sources
    ├── style-reference.png  # the locked-style sample sheet
    └── ...
```

**Filename rule:** `<order>-<short-slug>.png`. Short slug, not the full
chapter slug — image filenames don't need URL fidelity.

---

## Generation Workflow (Phase 3)

1. **Lock style** — generate 3 chapter samples (Despertar, Capacidad Negativa,
   Raíces y Alas) with explicit style prompt. Iterate until consistent.
2. **Save the locked prompt template** to `images/sources/PROMPT-template.md`
3. **Batch generate** the remaining 14 chapter openers using the template,
   varying only the per-chapter motif
4. **Generate part openers** using a related but distinct prompt template
   (slightly darker, no human figure unless symbolic)
5. **Cover** — separate process, more iteration, more direction
6. **Author photo** — photograph or edit existing
7. **Quality pass** — view all 22 assets together as a sheet. Anything that
   breaks the visual language gets regenerated.

### Prompt template (starting point — adapt before locking)

```
A chiaroscuro-style image, painterly with charcoal/etching feel, deep
contrast between warm cream light and cool deep shadow. Single subject:
[CHAPTER MOTIF]. Generous negative space. No text, no human figures unless
symbolic and silhouetted. Color palette restricted to deep black, warm
ivory, earth tones, with one minimal accent of deep vermillion. Aspect
ratio 3:2. Mood: contemplative, restrained, weighted with quiet meaning.
Reference: Käthe Kollwitz, Caravaggio, Hiroshi Sugimoto. Avoid: fantasy
aesthetics, hyperreal rendering, ornate detail, bright colors, "spiritual"
new-age symbolism.
```

---

## Tools

- **Midjourney v7** or **DALL-E 3** for batch generation
- **Photoshop / Affinity Photo** for color grading + final touches
- **Figma** for cover layout (text + image composition)
- **ImageMagick** for batch resize / format conversion if needed

---

## Acceptance Criteria

A finished image is ready when:
- [ ] Style matches the locked sample sheet
- [ ] Color palette stays in the 6 locked hexes (or near them)
- [ ] No AI-tell artifacts (warped hands, illegible text, watermark traces)
- [ ] Reads at small sizes (chapter cards in lists)
- [ ] Sits in the program — view alongside neighbors and verify coherence
- [ ] Source file (Figma/PSD if applicable) saved to `images/sources/`

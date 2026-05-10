#!/usr/bin/env python3
"""
split-source.py

Splits the original Notion export of "Manual Sobre el Despertar" into
per-chapter markdown files with YAML frontmatter under manuscript/.

The source export is monolithic. This script is a one-shot importer:
once chapters land in manuscript/, those files become canonical and
you should NOT re-run this script (it would clobber editorial work).

Usage:
    python3 scripts/split-source.py /path/to/notion-export.md
"""

import sys
from pathlib import Path
from textwrap import dedent

REPO = Path(__file__).resolve().parent.parent
MANUSCRIPT = REPO / "manuscript"

# Each split: (output_relpath, line_start, line_end, frontmatter_dict)
# Line numbers are 1-indexed inclusive, matching `grep -n` output against
# the original Notion export (4926 lines).
SPLITS = [
    # --- Frontmatter ---
    ("00-frontmatter/00-notas-del-autor.md", 13, 21, {
        "title": "Notas del Autor",
        "slug": "notas-del-autor",
        "section": "frontmatter",
        "order": 1,
    }),
    ("00-frontmatter/01-introduccion.md", 23, 116, {
        "title": "Introducción del Libro",
        "slug": "introduccion",
        "section": "frontmatter",
        "order": 2,
    }),
    ("00-frontmatter/02-como-usar-este-libro.md", 174, 247, {
        "title": "Cómo Usar Este Libro",
        "slug": "como-usar-este-libro",
        "section": "frontmatter",
        "order": 3,
    }),

    # --- Parte I: Despertar - Construyendo Tu Centro ---
    ("parte-1-despertar/00-introduccion-parte-1.md", 248, 298, {
        "title": "Introducción a Parte I",
        "slug": "introduccion-parte-1",
        "section": "parte-1-despertar",
        "part_number": 1,
        "part_title": "Despertar — Construyendo Tu Centro",
        "order": 0,
    }),
    ("parte-1-despertar/01-sobre-despertar.md", 299, 530, {
        "title": "Sobre Despertar",
        "slug": "sobre-despertar",
        "section": "parte-1-despertar",
        "part_number": 1,
        "chapter_number": 1,
        "order": 1,
    }),
    ("parte-1-despertar/02-sobre-construirte-para-poder-construir-con-otros.md", 531, 760, {
        "title": "Sobre Construirte Para Poder Construir Con Otros",
        "slug": "sobre-construirte-para-poder-construir-con-otros",
        "section": "parte-1-despertar",
        "part_number": 1,
        "chapter_number": 2,
        "order": 2,
    }),
    ("parte-1-despertar/03-sobre-la-ligereza-necesaria.md", 761, 961, {
        "title": "Sobre La Ligereza Necesaria",
        "slug": "sobre-la-ligereza-necesaria",
        "section": "parte-1-despertar",
        "part_number": 1,
        "chapter_number": 3,
        "order": 3,
    }),
    ("parte-1-despertar/04-sobre-el-crecimiento-que-solo-pasa-en-la-oscuridad.md", 962, 1134, {
        "title": "Sobre El Crecimiento Que Solo Pasa En La Oscuridad",
        "slug": "sobre-el-crecimiento-que-solo-pasa-en-la-oscuridad",
        "section": "parte-1-despertar",
        "part_number": 1,
        "chapter_number": 4,
        "order": 4,
    }),
    ("parte-1-despertar/05-sobre-capacidad-negativa.md", 1135, 1566, {
        "title": "Sobre Capacidad Negativa",
        "slug": "sobre-capacidad-negativa",
        "section": "parte-1-despertar",
        "part_number": 1,
        "chapter_number": 5,
        "order": 5,
    }),

    # --- Parte II: Integración Interna ---
    ("parte-2-integracion-interna/00-introduccion-parte-2.md", 1567, 1641, {
        "title": "Introducción a Parte II",
        "slug": "introduccion-parte-2",
        "section": "parte-2-integracion-interna",
        "part_number": 2,
        "part_title": "Integración Interna — Sosteniendo Paradojas Contigo Mismo",
        "order": 0,
    }),
    ("parte-2-integracion-interna/01-sobre-vivir-entre-el-ideal-y-lo-real.md", 1642, 1843, {
        "title": "Sobre Vivir Entre el Ideal y lo Real",
        "slug": "sobre-vivir-entre-el-ideal-y-lo-real",
        "section": "parte-2-integracion-interna",
        "part_number": 2,
        "chapter_number": 6,
        "order": 1,
    }),
    ("parte-2-integracion-interna/02-sobre-vivir-entre-ser-y-devenir.md", 1844, 2153, {
        "title": "Sobre Vivir Entre Ser y Devenir",
        "slug": "sobre-vivir-entre-ser-y-devenir",
        "section": "parte-2-integracion-interna",
        "part_number": 2,
        "chapter_number": 7,
        "order": 2,
    }),
    ("parte-2-integracion-interna/03-sobre-vivir-entre-ambicion-y-contentamiento.md", 2154, 2401, {
        "title": "Sobre Vivir Entre Ambición y Contentamiento",
        "slug": "sobre-vivir-entre-ambicion-y-contentamiento",
        "section": "parte-2-integracion-interna",
        "part_number": 2,
        "chapter_number": 8,
        "order": 3,
    }),
    ("parte-2-integracion-interna/04-sobre-ver-completitud-donde-parece-haber-falta.md", 2402, 2591, {
        "title": "Sobre Ver Completitud Donde Parece Haber Falta",
        "slug": "sobre-ver-completitud-donde-parece-haber-falta",
        "section": "parte-2-integracion-interna",
        "part_number": 2,
        "chapter_number": 9,
        "order": 4,
    }),
    ("parte-2-integracion-interna/05-sobre-vivir-entre-instinto-y-civilizacion.md", 2592, 2774, {
        "title": "Sobre Vivir Entre Instinto y Civilización",
        "slug": "sobre-vivir-entre-instinto-y-civilizacion",
        "section": "parte-2-integracion-interna",
        "part_number": 2,
        "chapter_number": 10,
        "order": 5,
    }),
    ("parte-2-integracion-interna/06-sobre-relacionarte-con-tu-luz-sin-perderte-en-ella.md", 2775, 3073, {
        "title": "Sobre Relacionarte Con Tu Luz Sin Perderte En Ella",
        "slug": "sobre-relacionarte-con-tu-luz-sin-perderte-en-ella",
        "section": "parte-2-integracion-interna",
        "part_number": 2,
        "chapter_number": 11,
        "order": 6,
    }),
    ("parte-2-integracion-interna/07-sobre-discernir-entre-hacer-y-permitir.md", 3074, 3279, {
        "title": "Sobre Discernir Entre Hacer y Permitir",
        "slug": "sobre-discernir-entre-hacer-y-permitir",
        "section": "parte-2-integracion-interna",
        "part_number": 2,
        "chapter_number": 12,
        "order": 7,
    }),

    # --- Parte III: Integración Relacional ---
    ("parte-3-integracion-relacional/00-introduccion-parte-3.md", 3280, 3370, {
        "title": "Introducción a Parte III",
        "slug": "introduccion-parte-3",
        "section": "parte-3-integracion-relacional",
        "part_number": 3,
        "part_title": "Integración Relacional — Sosteniendo Paradojas En Relaciones",
        "order": 0,
    }),
    ("parte-3-integracion-relacional/01-sobre-vivir-entre-dar-y-recibir.md", 3371, 3620, {
        "title": "Sobre Vivir Entre Dar y Recibir",
        "slug": "sobre-vivir-entre-dar-y-recibir",
        "section": "parte-3-integracion-relacional",
        "part_number": 3,
        "chapter_number": 13,
        "order": 1,
    }),
    ("parte-3-integracion-relacional/02-sobre-dar-segun-lo-que-el-otro-puede-recibir.md", 3621, 3835, {
        "title": "Sobre Dar Según Lo Que El Otro Puede Recibir",
        "slug": "sobre-dar-segun-lo-que-el-otro-puede-recibir",
        "section": "parte-3-integracion-relacional",
        "part_number": 3,
        "chapter_number": 14,
        "order": 2,
    }),
    ("parte-3-integracion-relacional/03-sobre-vivir-entre-solitud-y-comunidad.md", 3836, 4044, {
        "title": "Sobre Vivir Entre Solitud y Comunidad",
        "slug": "sobre-vivir-entre-solitud-y-comunidad",
        "section": "parte-3-integracion-relacional",
        "part_number": 3,
        "chapter_number": 15,
        "order": 3,
    }),
    ("parte-3-integracion-relacional/04-sobre-vivir-entre-raices-y-alas.md", 4045, 4335, {
        "title": "Sobre Vivir Entre Raíces y Alas",
        "slug": "sobre-vivir-entre-raices-y-alas",
        "section": "parte-3-integracion-relacional",
        "part_number": 3,
        "chapter_number": 16,
        "order": 4,
    }),
    ("parte-3-integracion-relacional/05-sobre-vivir-entre-estructura-y-fluidez.md", 4336, 4715, {
        "title": "Sobre Vivir Entre Estructura y Fluidez",
        "slug": "sobre-vivir-entre-estructura-y-fluidez",
        "section": "parte-3-integracion-relacional",
        "part_number": 3,
        "chapter_number": 17,
        "order": 5,
    }),

    # --- Back matter ---
    ("99-back/00-epilogo.md", 4716, 4926, {
        "title": "Epílogo: El Camino Continúa",
        "slug": "epilogo",
        "section": "back",
        "order": 1,
    }),
]


def yaml_value(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if v is None:
        return "null"
    s = str(v)
    if any(c in s for c in [":", "#", "—", "&", "*", "!", "|", ">", "'", '"', "%", "@", "`"]):
        return '"' + s.replace('"', '\\"') + '"'
    return s


def build_frontmatter(meta):
    lines = ["---"]
    lines.append(f"title: {yaml_value(meta['title'])}")
    lines.append(f"slug: {yaml_value(meta['slug'])}")
    lines.append(f"section: {yaml_value(meta['section'])}")
    if "part_number" in meta:
        lines.append(f"part_number: {yaml_value(meta['part_number'])}")
    if "part_title" in meta:
        lines.append(f"part_title: {yaml_value(meta['part_title'])}")
    if "chapter_number" in meta:
        lines.append(f"chapter_number: {yaml_value(meta['chapter_number'])}")
    lines.append(f"order: {yaml_value(meta['order'])}")
    lines.append("language: es")
    lines.append('book: manual-sobre-el-despertar')
    lines.append("status: draft")
    lines.append('editorial_pass: none  # none | copy | structural | polish | done')
    lines.append("---")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip())
        sys.exit(2)

    source = Path(sys.argv[1]).expanduser().resolve()
    if not source.is_file():
        print(f"ERROR: source file not found: {source}", file=sys.stderr)
        sys.exit(1)

    with source.open(encoding="utf-8") as f:
        all_lines = f.readlines()

    written = 0
    for relpath, start, end, meta in SPLITS:
        body = "".join(all_lines[start - 1:end]).rstrip() + "\n"
        out_path = MANUSCRIPT / relpath
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if out_path.exists():
            print(f"  SKIP (exists): {relpath}")
            continue
        with out_path.open("w", encoding="utf-8") as out:
            out.write(build_frontmatter(meta))
            out.write("\n\n")
            out.write(body)
        print(f"  wrote: {relpath}  ({end - start + 1} lines)")
        written += 1

    print(f"\nDone. {written}/{len(SPLITS)} files written under {MANUSCRIPT}")


if __name__ == "__main__":
    main()

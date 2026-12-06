# Pejona service illustrations

Six original, code-composed editorial vector illustrations created specifically for this website. These are **illustrations, not photographs**, and do not depict actual Pejona personnel, premises, customers, equipment inventory, or completed jobs.

## Files

Each theme has an editable, self-contained `.svg` source and a production `.webp` image. All sources use a 1200 × 900 viewBox; every WebP is 1200 × 900 pixels (4:3), RGB.

| Basename | Depicted scene |
| --- | --- |
| `tepovanie` | Office carpet extractor with hose and floor wand |
| `trafostanice` | Dry aisle sweeping in front of closed electrical cabinets; no touching apparatus, exposed components, spray, or water |
| `po-stavbe` | Post-renovation floor and window cleaning |
| `eventy` | After-event hall with tables, chairs and tabletop wiping |
| `vypratavanie` | Furniture clearing, packed boxes and wheeled handcart |
| `pravidelne` | Regular stairwell cleaning with janitorial trolley |

## Provenance and rendering

- Artwork: original programmatically composed SVG geometry for this project; no stock images, photo crops, downloaded artwork, image-generation API, or third-party visual assets.
- Palette: Pejona blue `#155986`, pale background `#eaf4fa`, ink `#17364d`, with muted architectural and natural accents.
- Runtime dependencies: none. SVG sources contain inline geometry only, with no external fonts, scripts, linked images or network references.
- Export: locally rendered using installed `rsvg-convert` (librsvg), then encoded using Pillow as WebP, quality 93, method 6. CairoSVG was not installed; no packages were installed.
- Verification: all six WebP files reopened with Pillow and confirmed as 1200 × 900. A six-image contact sheet was visually inspected for distinct compositions, rendering, and clipping.

To regenerate a raster, render the corresponding SVG to a 1200 × 900 PNG using an SVG renderer such as librsvg, then encode to WebP. Preserve the editable SVG as the source of truth.

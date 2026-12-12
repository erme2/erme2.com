# erme2.com alternatives (Claude)

Four design directions with the same content: blueprint, flow, circuit, whiteboard.
Open `index.html` to compare. Kept outside `src/` and `public/` so it does not touch Codex's work or the Astro build.

- `src/content.py` — all copy and facts, shared by every direction
- `src/common.py` — shared HTML parts (SEO head, JSON-LD, nav, sections, analytics attributes)
- `src/d_<name>.py` — one file per direction: CSS + code-generated SVG artwork
- Rebuild: `cd src && python3 build.py` (writes to `src/out/`; copy to this folder)

Fonts load from Google Fonts. Pages are `noindex` while they are proposals.
Links to `/cv/...` resolve once moved into the Astro site.

## FigCraft files

`make-figcraft.sh` builds `<design>/<design>.figcraft` from `<design>/figcraft/<design>.commands.json` with your local `figcraft-cli`.
The commands were made with Codex's exporter (`src/export-figcraft.mjs`, patched to skip visually hidden text and keep SVG fonts).
They hold absolute paths to this folder, so regenerate after moving it:
`CHROME=... node src/export-figcraft.mjs <design> . <design>/figcraft` (font list in `../../.taste-skill`-style manifest; see the script).
Fonts are self-hosted in `fonts/` (OFL) and used by both the pages and FigCraft.

## Background anatomy drawings (blueprint)

`src/kbd/build.mjs` (keyboard), `engine.mjs` (V8 parts catalogue) and `figures.mjs` (reflex camera, AI accelerator card, rotary phone) draw the section backgrounds with the kit from the anatomy skill (github.com/wheresryan22/anatomy, MIT).
Run it with `ANATOMY_KIT=<path to anatomy>/kit/iso-kit.mjs node src/kbd/build.mjs`; then `python3 src/kbd/slim.py src/kbd/*.svg` writes the `.min.svg` files that `d_blueprint.py` inlines at 25% opacity, scaled to cover each whole section (violet on purple blocks, grey on light ones).


GATE: PASS — Editorial, Signal, Studio
GATE: OPEN 1 — Blueprint (heading hierarchy)

# Four directions for erme2.com

Current validation and limitations are recorded below.

## Brief and content

Kind: service; engineering leadership and software consulting. Primary action: Email Arduino.
Audience: hiring teams looking for an engineering leader, and companies looking for hands-on consulting.
Voice: first person, technically specific, direct; describe supported work rather than promise unsupported outcomes.

The existing homepage now features Omango and uses the same project content as the proposals. Omango is described as a native SwiftUI macOS app for copying original photographs from iPhoto/Photos libraries to Amazon S3 or a folder, with SQLite export records and folder checks. Pane reflects the current one-organization-per-installation architecture and its own database, maps, authentication, roles and controlled CRUD. The existing career dates, achievements, CV and contact destinations are preserved. PostHog tracking remains wired in.

Sources: existing portfolio/CV material and the local Omango, Pane, Latte and Yaup project documentation. No clients, testimonials, commercial results or product metrics were invented. The project visuals are Omango's own design references; example values inside those designs are not portfolio performance claims.

## Directions

| Proposal | Type and palette | Hero and emphasis | System deal |
|---|---|---|---|
| taste-1 · Editorial | Newsreader + Hanken Grotesk; blush-aubergine | Split hero led by Omango, warm editorial tone | Split nav, dark footer, space rhythm, arrow buttons |
| taste-2 · Blueprint | Hanken Grotesk; swap-pastels | Statement hero, services first, blue consulting direction | Centre nav, columns footer, surface pairs, block buttons |
| taste-3 · Signal | Schibsted Grotesk; card-pastels | Large type, career first, open project index | Centre nav, dark footer, surface pairs, tonal buttons |
| taste-4 · Studio | Onest; white-signal-red | Split hero led by the intentional sideways portrait; compact desktop project rows | Centre nav, columns footer, space rhythm, tonal buttons |

Each direction uses the unchanged design-taste-frontend 2.5.1 system, layout and motion files, with its hero entrance and the dealt word-highlight statement moment. No shader, scene, effect or looping animation was added. The warm palette gives the work a human editorial voice; blue supports a measured consulting offer; the white/pink direction puts the career in large type; the restrained red direction gives the portrait the strongest identity role. The exact recorded deals and original token output are in `.taste-skill`.

The portrait is deliberately sideways to express unconventional thinking. Its pixels and orientation remain unchanged (SHA-256 `338080339c9feec8c61169a95e38b6b28973785d4b9eb2cd2f3a1068fd686efd`). It is the supplied 300×300 image, so the large Studio rendering can look soft. No artificial upscale was substituted.

## Review and edit

Run `npm run dev -- --host 127.0.0.1 --port 4321`, then open `http://localhost:4321/designs/`.
The comparison page links all four live alternatives, full desktop/mobile browser previews and native FigCraft documents. These proposal routes are marked noindex. The original homepage remains at `/` with the content refresh.

Each native document is under `public/designs/taste-N/taste-N.figcraft`, with desktop and mobile frames. Text is editable line by line to preserve browser wrapping; images are embedded, and backgrounds, frames and rules are native layers. Motion is captured at rest. CSS-generated link arrows may differ from the browser. Web fonts and their OFL licenses are packaged locally under `public/designs/fonts`; the same families are available in FigCraft's own font download store.

To regenerate one native document after a browser build:

```sh
npm run build
node src/components/design/export-figcraft.mjs dist/designs/taste-1 dist .taste-skill/taste-1/export
/Users/erme2/.local/bin/figcraft-cli run .taste-skill/taste-1/export/taste-1.commands.json --out public/designs/taste-1/taste-1.figcraft
```

The exporter is adapted from the existing Omango native-layer workflow. Its command JSON contains absolute asset paths and should be regenerated after moving the repository. Browser QA uses the skill's unmodified scripts, one CPU headless Chrome at a time, with isolated temporary profiles and a ten-minute timeout per command.

No deployment, push or implementation commit was made. The user-approved plan was committed separately as `2f1aefd`. Preexisting changes to AGENTS.md and the older Verso plan were left untouched.

## Validation results

Checked at 2026-12-11T16:55:41.929054+00:00.

| Design | Finish gate | Responsive layout | Copy lint | Performance |
|---|---|---|---|---|
| taste-1 | GATE: PASS | 0 findings at five sizes | 0 FAIL / 0 WARN | 0 FAIL |
| taste-2 | GATE: OPEN 1 | 0 findings at five sizes | 0 FAIL / 0 WARN | 0 FAIL |
| taste-3 | GATE: PASS | 0 findings at five sizes | 0 FAIL / 0 WARN | 0 FAIL |
| taste-4 | GATE: PASS | 0 findings at five sizes | 0 FAIL / 0 WARN | 0 FAIL |

Responsive layout was checked at 1440×900, 1024×768, 820×1180, 768×1024 and 390×844, with headline stress tests enabled. Gate checks include the narrow 320px view, menu state, keyboard/focus checks and reduced motion. Gate results above apply to the depth styling; the subsequent owner-requested authorship correction was rebuilt, copy-linted, rendered into all browser previews and native documents, and performance-checked. No extra gate round is claimed for that copy correction.

Blueprint has one open FAIL: its desktop H1 and H2 are both 48px. It is a review proposal, not a fully cleared production design. The [design-taste skill](/Users/erme2/.codex/skills/design-taste-frontend/SKILL.md) requires “three rounds at most”; all three rounds were used, so this remaining hierarchy issue is reported rather than silently bypassed.

Waivers retained:
- **gaming-suspect**: Unmodified posthog-js dependency detects bots for analytics. The portfolio source contains no headless detection and shows identical content to visitors and validation.
- **no-visual**: This is a factual repository index, not a product feature section. Project names, descriptions, stacks and working repository links are its content; Omango has its own visual case study.
- **no-visual**: This is an employment history with roles, dates and supported achievements. Unrelated stock people would misrepresent the client and reduce the usefulness of this resume section.
- **no-visual**: The consulting offer is paired with a structured capability matrix and a supported employment example. It is a text-led professional profile, not a product feature demonstration.
- **photo-upscale**: The user explicitly wants this original 300px sideways portrait as an identity statement. Preserve its pixels and intentional orientation rather than inventing detail; the large rendering is knowingly soft and is disclosed in the review report.

Non-blocking performance warnings: below-fold images not lazy, font bytes, font files, oversized images (natural > 2.2x shown), upscaled images (natural < 0.75x shown). Local timings are not production or mobile-network benchmarks. The files use compressed local WOFF2 fonts and Omango’s existing small web icon. No new project dependencies were added.

All four native files reopen with their fonts available. Each contains editable desktop and mobile frames, embedded images, per-line editable text and native shadow effects. They are not flattened page screenshots. All local link and asset checks are recorded separately. No deployment or implementation commit was made.


## Depth iteration

Owner feedback: the first alternatives felt too flat. Retained the recorded palettes and typefaces, adding material edges, contact shadows and raised real Omango application windows. Blueprint and Signal now include an Omango hero visual on desktop; Studio uses a layered photographic frame with the portrait pixels and orientation untouched. Claude's alternatives remain unchanged. The native FigCraft documents and browser previews were refreshed for this revision, including editable shadow effects.

## Owner correction: Omango authorship

The owner has never used Swift and wrote none of Omango’s code. AI wrote it all. Removed SwiftUI from personal capability lists in both sets of alternatives; retain it only as Omango’s implementation technology. Updated shared project copy, homepage and generated Claude pages to make code authorship explicit. Claude’s visual design remains unchanged.

Final local checks: 136 internal links, assets and font references resolve; contacts, CV, analytics hooks and the unchanged portrait were verified. `git diff --check` passes. Local comparison server: http://127.0.0.1:4321/designs/.

# branded-website

A Claude skill for building **branded, trustworthy websites** with advanced design, a brand-tuned background, and polished animation.

Instead of letting style, background art and motion pull in different directions, the skill runs one fixed order where each step inherits from the last:

**Brand → Design system → Taste → Background → Layout & trust → Animation → Checks**

Each step loads a specialist skill for the craft; this skill holds the rules that connect them.

## What it does

- **Picks an intensity level** for the brand: *Quiet* (finance, legal, health), *Confident* (SaaS, consultancies) or *Expressive* (agencies, studios, launches). Background strength and animation follow from it.
- **Builds a design system** as CSS custom properties, including shared motion tokens and a hard `--dur-max` limit per level (600 / 800 / 1200 ms).
- **Chooses a background** from a menu of 15 styles (flow fields, particles, mesh gradient, perspective grid, dither, globe, liquid glass and more), or uses **your own image, video, code sketch or embed**. See [Backgrounds](#backgrounds) below.
- **Builds trust in:** a clear hero, proof near the top, reachable contact details, accessibility, and **no fabricated testimonials, clients or statistics**. Missing proof becomes a visible placeholder. See [`references/trust-checklist.md`](references/trust-checklist.md).
- **Animates with purpose,** using only `transform` and `opacity`, respecting `prefers-reduced-motion`, with the background paused when the tab is hidden.
- **Runs required checks** before finishing, including [`scripts/check_motion.py`](scripts/check_motion.py), which flags any CSS animation longer than the level allows, and reports them in a checks table.

## Backgrounds

The skill picks one of 15 background styles to match the brand, or uses your own image, video, code sketch or embed.

| | | |
|:---:|:---:|:---:|
| <img src="docs/previews/01-flow-lines.gif" width="250" alt="Flow lines"><br>**01 Flow lines** · L1–L3 | <img src="docs/previews/02-particles.gif" width="250" alt="Particles"><br>**02 Particles** · L2–L3 | <img src="docs/previews/03-mesh-gradient.gif" width="250" alt="Mesh gradient"><br>**03 Mesh gradient** · L1–L2 |
| <img src="docs/previews/04-atmospheric-light.gif" width="250" alt="Atmospheric light"><br>**04 Atmospheric light** · L2–L3 | <img src="docs/previews/05-perspective-grid.gif" width="250" alt="Perspective grid"><br>**05 Perspective grid** · L2–L3 | <img src="docs/previews/06-dither.gif" width="250" alt="Dither"><br>**06 Dither / pixel** · L2–L3 |
| <img src="docs/previews/07-laser-beam.gif" width="250" alt="Laser beam"><br>**07 Laser beam** · L3 | <img src="docs/previews/08-preset-waves.gif" width="250" alt="Preset waves"><br>**08 Preset waves** · L1–L3 | <img src="docs/previews/09-designer-scene.gif" width="250" alt="Designer scene"><br>**09 Designer scene** · L2–L3 |
| <img src="docs/previews/10-gooey-blobs.gif" width="250" alt="Gooey blobs"><br>**10 Gooey blobs** · L2–L3 | <img src="docs/previews/11-contour-lines.gif" width="250" alt="Contour lines"><br>**11 Contour lines** · L1–L2 | <img src="docs/previews/12-particle-globe.gif" width="250" alt="Particle globe"><br>**12 Particle globe** · L2–L3 |
| <img src="docs/previews/13-cursor-ripples.gif" width="250" alt="Cursor ripples"><br>**13 Cursor ripples** · L2–L3 | <img src="docs/previews/14-liquid-glass.gif" width="250" alt="Liquid glass"><br>**14 Liquid glass** · L2–L3 | <img src="docs/previews/15-still-gradient.png" width="250" alt="Still gradient"><br>**15 Still gradient** · L1 |

**How it chooses:** your own artwork first, then a style you name ("use the mesh gradient", "background 11"), otherwise it picks by the brand's intensity level (L1 quiet, L2 confident, L3 expressive) and personality.

**How to configure:** every site gets the same settings, so you can retune the background without touching drawing code:

```css
/* styles/tokens.css */
--bg-speed: 1;         /* 0 = frozen, 2 = double speed */
--bg-intensity: 0.6;   /* 0–1 visibility */
--bg-color-1: var(--color-accent);
--bg-scrim: 0.5;       /* shading behind text */
```

```js
// scripts/background.js
const BG_CONFIG = { style: 'flow-lines', source: null, scope: 'page', density: 1, interactive: true, maxFps: 60 };
```

**[Full backgrounds guide →](BACKGROUNDS.md)** covers each style, the skill it uses, every setting, own-artwork handling, and recipes per industry. For an interactive version, open [`docs/background-gallery.html`](docs/background-gallery.html) locally in a browser.

## Output

```
site/
├── index.html
├── styles/tokens.css      # design tokens incl. motion
├── styles/main.css
├── assets/background/     # your own artwork, if supplied
├── scripts/background.js
├── scripts/motion.js
└── BRAND.md               # brand summary, voice rules, intensity, background choice
```

## Install

### Claude Code

```bash
git clone https://github.com/G-ULAGAMADHAVAN/branded-website.git ~/.claude/skills/branded-website
```

Then ask for a site, or type `/branded-website`:

```
/branded-website Build a homepage for my yoga studio "Still Water", calm and warm, main action is booking a class
```

### claude.ai

Download or build a `.skill` file (a zip of this folder) and upload it under **Settings → Capabilities → Skills**. Code execution must be enabled.

## Companion skills

This skill orchestrates other skills. It works without them (the workflow, background menu, trust checklist and motion checker are self-contained), but results are best with them installed:

| Step | Skills |
|---|---|
| Brand & system | `brand`, `design-system`, `design-taste-frontend`, `ui-ux-pro-max` |
| Background | `algorithmic-art` ([Anthropic skills](https://github.com/anthropics/skills)), plus the background skills listed in `references/backgrounds.md` |
| Layout & trust | `landing-page`, `product-proof-saas`, `company-logos`, `build-awwwards-quality-sites` |
| Animation | `animation-systems`, `choreograph`, `animate`, `gsap`, `animation-on-scroll`, `staggered-word-reveal`, `masked-reveal`, `gradient-border-flashlight`, `reveal-hover-effect`, `3d-feature-objects` |
| Checks | `animation-performance`, `mobile-native`, `audit-ai-design-slop` |

Most of the design and animation skills come from [MengTo/Skills](https://github.com/MengTo/Skills).

## Tests

`evals/` holds two test cases (a quiet finance firm and an expressive design studio) in the layout `claude plugin eval` reads:

```bash
claude plugin eval . --allow-tools Write,Edit,Bash
```

In the first benchmark the skill passed 94% of checks against 75% without it. The biggest gains were no fabricated proof, shared motion tokens, and a calmer background for the finance brand.

## Check a site's motion

```bash
python3 scripts/check_motion.py path/to/site            # uses --dur-max from the site's CSS
python3 scripts/check_motion.py path/to/site --max-ms 600
```

## License

MIT. See [LICENSE](LICENSE).

# branded-website

A Claude skill for building **branded, trustworthy websites** with advanced design, a brand-tuned background, and polished animation.

Instead of letting style, background art and motion pull in different directions, the skill runs one fixed order where each step inherits from the last:

**Brand → Design system → Taste → Background → Layout & trust → Animation → Checks**

Each step loads a specialist skill for the craft; this skill holds the rules that connect them.

## What it does

- **Picks an intensity level** for the brand: *Quiet* (finance, legal, health), *Confident* (SaaS, consultancies) or *Expressive* (agencies, studios, launches). Background strength and animation follow from it.
- **Builds a design system** as CSS custom properties, including shared motion tokens and a hard `--dur-max` limit per level (600 / 800 / 1200 ms).
- **Chooses a background** from a menu of 15 styles (flow fields, particles, mesh gradient, perspective grid, dither, globe, liquid glass and more), or uses **your own image, video, code sketch or embed**. See [`references/backgrounds.md`](references/backgrounds.md) and the live [background gallery](https://g-ulagamadhavan.github.io/branded-website/background-gallery.html) ([source](docs/background-gallery.html)).
- **Builds trust in:** a clear hero, proof near the top, reachable contact details, accessibility, and **no fabricated testimonials, clients or statistics**. Missing proof becomes a visible placeholder. See [`references/trust-checklist.md`](references/trust-checklist.md).
- **Animates with purpose,** using only `transform` and `opacity`, respecting `prefers-reduced-motion`, with the background paused when the tab is hidden.
- **Runs required checks** before finishing, including [`scripts/check_motion.py`](scripts/check_motion.py), which flags any CSS animation longer than the level allows, and reports them in a checks table.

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

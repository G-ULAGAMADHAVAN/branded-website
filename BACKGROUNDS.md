# Backgrounds

The `branded-website` skill gives every site a background that fits the brand. It can generate one of **15 styles**, or use **your own artwork**. Every background exposes the same small set of settings, so you can change it later without touching the drawing code.

**Interactive gallery:** [`docs/background-gallery.html`](docs/background-gallery.html). Download the repo and open that file in a browser to hover the previews, filter by level, and view any style full-screen behind a sample headline.

## Contents

- [How the skill chooses](#how-the-skill-chooses)
- [The 15 styles](#the-15-styles)
- [Your own artwork](#your-own-artwork)
- [Configuring a background](#configuring-a-background)
- [Recipes](#recipes)
- [Rules every background follows](#rules-every-background-follows)

---

## How the skill chooses

The skill decides in this order:

1. **Your own artwork.** If you supply an image, video, code sketch or embed, it is used. Your art always wins.
2. **A style you name.** Say *"mesh gradient"* or *"background 11"* and the skill uses it, tuned to the brand's intensity level.
3. **Otherwise the skill picks** from the menu below by the brand's **intensity level** and **personality**. The default is a custom generative piece (`flow-lines` family) whose algorithm is invented from the brand's adjectives, e.g. *precise* → ordered flow lines, *warm* → soft organic noise, *bold* → high-energy particles.

The intensity level comes from the brand step:

| Level | For | Background feel | Default `--bg-intensity` |
|---|---|---|---|
| **L1 Quiet** | Finance, legal, healthcare, government | Still or barely moving, low contrast | `0.3` |
| **L2 Confident** | SaaS, consultancies, premium products | Slow drift, low contrast | `0.55` |
| **L3 Expressive** | Agencies, studios, portfolios, launches | Bold, visible, reacts to the cursor | `0.85` |

The choice and the reason are written to the site's `BRAND.md`.

---

## The 15 styles

Previews are short sketches recorded from the [gallery](docs/background-gallery.html). On a real site, the skill builds the full version with the listed skill (WebGL, shaders or a library) in the brand's own colours.

| | Style | Use it for |
|---|---|---|
| <img src="docs/previews/01-flow-lines.gif" width="280" alt="Flow lines preview"> | **01 · Flow lines**<br>`flow-lines` · L1 L2 L3<br>Skill: `anthropic-skills:algorithmic-art` | Any brand. The algorithm is invented from the brand's personality, so it is the most personal option. Calm when slow. |
| <img src="docs/previews/02-particles.gif" width="280" alt="Particles preview"> | **02 · Particles**<br>`particles` · L2 L3<br>Skill: `algorithmic-art`, `ambient-section-particles` | Energy, craft and warmth: embers, dust, stars or petals. Avoid on L1 unless very sparse. |
| <img src="docs/previews/03-mesh-gradient.gif" width="280" alt="Mesh gradient preview"> | **03 · Mesh gradient**<br>`mesh-gradient` · L1 L2<br>Skill: `mesh-gradient-dark-blue-clean` | SaaS, fintech, premium products. Soft colour fields that drift slowly. |
| <img src="docs/previews/04-atmospheric-light.gif" width="280" alt="Atmospheric light preview"> | **04 · Atmospheric light**<br>`atmospheric-light` · L2 L3<br>Skill: `atmosphere-background` | Dark premium, AI and luxury. Vertical light folds with a warm corner glow. Not for light themes. |
| <img src="docs/previews/05-perspective-grid.gif" width="280" alt="Perspective grid preview"> | **05 · Perspective grid**<br>`perspective-grid` · L2 L3<br>Skill: `background-grid-webgl` | Tech, data, infrastructure, AI. Avoid for warm, human brands. |
| <img src="docs/previews/06-dither.gif" width="280" alt="Dither preview"> | **06 · Dither / pixel**<br>`dither` · L2 L3<br>Skill: `dither-background` | Developer tools, retro and edgy editorial. Avoid for finance, health, luxury. |
| <img src="docs/previews/07-laser-beam.gif" width="280" alt="Laser beam preview"> | **07 · Laser beam**<br>`laser-beam` · L3<br>Skill: `webgl-laser` | Bold launches and tech events. Never for calm brands. |
| <img src="docs/previews/08-preset-waves.gif" width="280" alt="Preset waves preview"> | **08 · Preset waves**<br>`preset-waves` · L1 L2 L3<br>Skill: `vantajs` | Fast results from ready presets (waves, fog, net, birds, clouds). Recognisable, so less unique. |
| <img src="docs/previews/09-designer-scene.gif" width="280" alt="Designer scene preview"> | **09 · Designer scene**<br>`designer-scene` · L2 L3<br>Skill: `unicorn-studio` | Agencies and launches with a scene built in Unicorn Studio. Needs your project ID; the preview is a stand-in. |
| <img src="docs/previews/10-gooey-blobs.gif" width="280" alt="Gooey blobs preview"> | **10 · Gooey blobs**<br>`gooey-blobs` · L2 L3<br>Skill: `gooey-blob-system` | Playful consumer and creative brands. Shapes merge like liquid. |
| <img src="docs/previews/11-contour-lines.gif" width="280" alt="Contour lines preview"> | **11 · Contour lines**<br>`contour-lines` · L1 L2<br>Skill: `algorithmic-art`, `interactive-topography` | Architecture, outdoors, geography, or finance as "terrain". |
| <img src="docs/previews/12-particle-globe.gif" width="280" alt="Particle globe preview"> | **12 · Particle globe**<br>`particle-globe` · L2 L3<br>Skill: `cobejs`, `globe-particles` | Global logistics, payments, networks. Not for local businesses. |
| <img src="docs/previews/13-cursor-ripples.gif" width="280" alt="Cursor ripples preview"> | **13 · Cursor ripples over image**<br>`cursor-ripples` · L2 L3<br>Skill: `shaders-cursor-ripples` | Photography, hospitality, luxury. Ripples over your own photo; needs a strong image. |
| <img src="docs/previews/14-liquid-glass.gif" width="280" alt="Liquid glass preview"> | **14 · Liquid glass**<br>`liquid-glass` · L2 L3<br>Skill: `refract-liquid-glass` | Modern product UI, Apple-like brands. A glass panel bends what is behind it. |
| <img src="docs/previews/15-still-gradient.png" width="280" alt="Still gradient preview"> | **15 · Still gradient + grain**<br>`still-gradient` · L1<br>CSS only | Regulated industries, maximum trust and speed. No motion. A real choice, not a fallback. |

---

## Your own artwork

Give the skill a file path or link in your request. It copies the file into `site/assets/background/` and handles it by type:

| Type | What the skill does |
|---|---|
| **Image** (JPG, PNG, WebP, AVIF, SVG) | Converts to WebP/AVIF with a JPG fallback, makes 2–3 sizes, checks the crop at phone width. Optional slow zoom/parallax on L2–L3. |
| **Video** (MP4, WebM, MOV) | Re-encodes to a muted MP4 + WebM loop around 1080p and under ~4 MB, adds a poster image and a pause button. Shows the poster under reduced motion or data-saver. |
| **Code art** (p5.js, canvas, shader) | Keeps your algorithm and only adds what is needed: token colours, tab-hidden pause, reduced-motion still frame, speed control. Lists every change. |
| **Embed** (Unicorn Studio, Spline, Rive, Lottie) | Loads it after the page content, with a still poster until ready. |

For any artwork, the skill adds a scrim behind text and checks contrast on the busiest part of the image. If the art clashes with the palette, the **palette's accent moves toward the art**, not the other way round. It never uses images pulled from the web as "your" artwork.

```
/branded-website Build a site for my bakery "Crumb". Use this video as the background: ~/Movies/dough-loop.mov
```

---

## Configuring a background

### Before building: say it in the request

| You want | Say |
|---|---|
| A specific style | *"Use the mesh gradient background"* or *"use background 11"* |
| Calmer or bolder | *"Keep the background very subtle"* / *"make the background bold and reactive"* |
| No motion | *"Static background, no animation"* (→ style 15, or a still frame of any style) |
| Hero only | *"Only put the background behind the hero"* |
| Your art | *"Use ~/Pictures/hero.jpg as the background"* |
| Specific colours | *"Background in navy and brass"* (they become design tokens first) |

### After building: edit two places

Every site the skill builds exposes the **same settings**, whatever style it uses.

**1. `styles/tokens.css`: look and speed** (no JavaScript needed)

```css
:root {
  --bg-speed: 1;          /* 0 = frozen, 0.5 = half speed, 2 = double */
  --bg-intensity: 0.6;    /* 0–1: how visible the background is */
  --bg-color-1: var(--color-accent);     /* the colours it draws with */
  --bg-color-2: var(--color-secondary);
  --bg-color-3: var(--color-surface);
  --bg-scrim: 0.5;        /* 0–1: shading behind text for readability */
}
```

**2. `scripts/background.js`: behaviour** (the block at the top)

```js
const BG_CONFIG = {
  style: 'flow-lines',   // any slug from the table above, or 'image' | 'video' | 'code' | 'embed'
  source: null,          // your artwork path, e.g. 'assets/background/hero.mp4'
  scope: 'page',         // 'page' = behind everything, 'hero' = hero section only
  density: 1,            // 0.25–2: fewer or more particles / lines / dots
  interactive: true,     // reacts to cursor and scroll
  maxFps: 60,            // lower to 30 for calmer motion and less battery use
};
```

| Setting | Where | Range | Effect |
|---|---|---|---|
| `--bg-speed` | CSS | `0`–`2` | Animation speed. `0` freezes on one frame. |
| `--bg-intensity` | CSS | `0`–`1` | Overall visibility and contrast. |
| `--bg-color-1..3` | CSS | any token | The palette the background draws with. Point them at design tokens, not raw hex. |
| `--bg-scrim` | CSS | `0`–`1` | Shading between the background and text. Raise it if text is hard to read. |
| `style` | JS | slug | Which style runs. Changing style to one the site wasn't built with means asking the skill to swap it. |
| `source` | JS | path | File for `image`, `video`, `code` or `embed`. |
| `scope` | JS | `page` / `hero` | Behind the whole page, or only the hero. |
| `density` | JS | `0.25`–`2` | Amount of detail. Lower it for calm brands or slow devices. |
| `interactive` | JS | `true` / `false` | Cursor and scroll reactions. Always off on touch screens and under reduced motion. |
| `maxFps` | JS | `15`–`60` | Frame-rate cap. `30` halves the work. |

### Or ask Claude to change it

```
Make the background half as fast and a little more subtle.
Swap the background to style 03, mesh gradient.
Use ~/Pictures/studio.jpg as the background instead.
```

---

## Recipes

| Brand | Style | Settings |
|---|---|---|
| Wealth manager (L1) | `contour-lines` or `still-gradient` | `--bg-speed: 0.3; --bg-intensity: 0.25; maxFps: 30; interactive: false` |
| B2B SaaS (L2) | `mesh-gradient` | `--bg-speed: 0.6; --bg-intensity: 0.5; density: 1` |
| AI startup (L2–L3) | `atmospheric-light` or `perspective-grid` | `--bg-intensity: 0.7; interactive: true` |
| Motion studio (L3) | `particles` | `--bg-speed: 1.2; --bg-intensity: 0.85; density: 1.5; interactive: true` |
| Hotel / photographer (L2) | `cursor-ripples` + own photo | `source: 'assets/background/lobby.jpg'; --bg-scrim: 0.6` |
| Developer tool (L2) | `dither` | `--bg-intensity: 0.4; density: 0.8; scope: 'hero'` |

---

## Rules every background follows

These are built in, whatever the style or settings:

- **Content wins:** text over the background meets WCAG AA contrast, with a scrim where needed.
- **Brand colours only,** read from design tokens at runtime.
- **Pauses when the tab is hidden,** and when off-screen if it is hero-only.
- **Reduced motion:** visitors who turn on "reduce motion" get a single still frame.
- **Performance:** pixel density capped at 2, less detail on small screens, libraries loaded from pinned versions.
- **Your art is yours:** only artwork you supply is used as "your" artwork.

Full rules for the skill are in [`references/backgrounds.md`](references/backgrounds.md).

# Background menu

Read this in Step 4. It has two parts: **A. Choosing a generated background** and **B. Using the user's own artwork**. If the user supplied artwork, go straight to B.

## Contents
- Standard settings (every background uses these)
- Choosing: the decision order
- A. Generated background menu (table)
- A. Shared rules for every generated background
- B. User's own artwork (image, video, code art, embed)
- B. Shared rules for own artwork

---

## Standard settings (every background uses these)

Every site exposes the same background settings in the same two places, whatever style was chosen. This lets the user (or a later session) change the background without reading the drawing code, so always write them, with a comment on each.

**1. CSS tokens** in `styles/tokens.css`, for look and speed:

```css
:root {
  --bg-speed: 1;          /* 0 = frozen, 0.5 = half speed, 2 = double */
  --bg-intensity: 0.6;    /* 0–1: how visible the background is (opacity / contrast) */
  --bg-color-1: var(--color-accent);     /* colours the background draws with,  */
  --bg-color-2: var(--color-secondary);  /* always pointing at design tokens     */
  --bg-color-3: var(--color-surface);
  --bg-scrim: 0.5;        /* 0–1: darkening/lightening behind text for legibility */
}
```

Default `--bg-intensity` by level: Level 1 = 0.3, Level 2 = 0.55, Level 3 = 0.85.

**2. A `BG_CONFIG` block** at the top of `scripts/background.js`, for behaviour:

```js
const BG_CONFIG = {
  style: 'flow-lines',   // menu row slug (see table), or 'image' | 'video' | 'code' | 'embed'
  source: null,          // own artwork path, e.g. 'assets/background/hero.mp4'
  scope: 'page',         // 'page' = fixed behind everything, 'hero' = hero section only
  density: 1,            // 0.25–2: multiplier for particles / lines / dots
  interactive: true,     // reacts to cursor and scroll (always off on touch + reduced motion)
  maxFps: 60,            // lower (e.g. 30) for heavy styles or Level 1 calm
};
```

The script reads the CSS tokens at start-up (and again on theme change) with `getComputedStyle(document.documentElement)`, so changing a colour, speed or intensity in `tokens.css` needs no JS edit. Styles that have no meaning for a setting ignore it (e.g. `density` for a still gradient) and say so in the comment.

Slugs for `style`: `flow-lines`, `particles`, `mesh-gradient`, `atmospheric-light`, `perspective-grid`, `dither`, `laser-beam`, `preset-waves`, `designer-scene`, `gooey-blobs`, `contour-lines`, `particle-globe`, `cursor-ripples`, `liquid-glass`, `still-gradient`.

---

## Choosing: the decision order

1. **The user supplied artwork** (image, video, sketch, embed) → Part B. Their art beats any generated option.
2. **The user named a style** ("mesh gradient", "particles", "grid") → use that row from the menu, even if it isn't the default for the intensity level. Tune its strength to the level instead.
3. **Otherwise** → pick from the menu by intensity level and brand personality. Prefer the rows marked for that level. When two fit, pick the one whose *idea* best expresses the brand's personality adjectives. A background should mean something: "steady growth" for a finance firm, "heat and transformation" for a studio named Kiln.

Write the choice and the reason into `BRAND.md` under "Background".

## A. Generated background menu

| # | Style | Skill to load | Levels | Good for | Avoid when |
|---|---|---|---|---|---|
| 1 | Flow lines / flow fields / custom generative idea | `anthropic-skills:algorithmic-art` | 1, 2, 3 | Anything; the most brand-specific option because the algorithm is invented for the brand | Never wrong, but slower to build |
| 2 | Particles (embers, dust, stars, petals) | `anthropic-skills:algorithmic-art` or `ambient-section-particles` | 2, 3 | Energy, craft, nature, warmth | Level 1 unless very sparse and slow |
| 3 | Mesh gradient (soft moving colour blobs) | `mesh-gradient-dark-blue-clean` | 1, 2 | SaaS, fintech, premium products | Brands that need texture or grit |
| 4 | Atmospheric light folds and glow | `atmosphere-background` | 2, 3 | Dark premium, AI, luxury | Light-themed brands |
| 5 | Perspective grid with haze | `background-grid-webgl` | 2, 3 | Tech, data, infrastructure, AI | Warm, human, hospitality brands |
| 6 | Dither / pixel texture | `dither-background` | 2, 3 | Developer tools, retro, editorial-edgy | Finance, healthcare, luxury |
| 7 | Laser beam | `webgl-laser` | 3 | Bold launches, tech events | Anything calm |
| 8 | Preset WebGL effects (waves, fog, net, birds, clouds) | `vantajs` | 1, 2, 3 | Fast results, prototypes | When the site must feel unique (presets are recognisable) |
| 9 | Designer-built interactive scene | `unicorn-studio` | 2, 3 | Agencies, launches; needs a Unicorn Studio project | No project ID available |
| 10 | Liquid / gooey blobs | `gooey-blob-system` | 2, 3 | Playful, consumer, creative | Serious B2B |
| 11 | Contour / topographic lines | `anthropic-skills:algorithmic-art` (static or slow), or `interactive-topography` for map data | 1, 2 | Architecture, outdoors, geography, finance ("terrain") | Busy pages, already line-heavy layouts |
| 12 | Globe or particle globe | `cobejs` or `globe-particles` | 2, 3 | Global logistics, payments, networks | Local businesses |
| 13 | Cursor ripples over an image | `shaders-cursor-ripples` | 2, 3 | Photography, luxury, hospitality; needs a strong image | No good image; WebGPU-only audiences |
| 14 | Liquid glass panels over a backdrop | `refract-liquid-glass` | 2, 3 | Modern product UI, Apple-like brands | Low-power devices as the main audience |
| 15 | Flat colour, gradient or subtle noise (no animation) | none: CSS only | 1 | Maximum trust and speed; regulated industries | The user asked for motion |

Row 15 is a real option, not a failure. A Level 1 brand with a still, well-chosen background often looks more trustworthy than one with motion.

### Shared rules for every generated background

These apply whatever row you pick, because they are what keep the background on-brand and trustworthy:

- **Colours come from the design tokens.** Read CSS custom properties at runtime (`getComputedStyle(document.documentElement)`) instead of hard-coding hex values. If a library needs colours at setup (Vanta, Unicorn Studio), pass the token values in.
- **Content wins.** Text over the background meets WCAG AA contrast. Add a scrim or gradient if it doesn't.
- **Layering:** `position: fixed; inset: 0; z-index: -1; pointer-events: none;` (or scoped to the hero if it is hero-only).
- **Performance:** cap device pixel ratio at 2, reduce density on narrow screens, pause on `visibilitychange`, and pause when off-screen if hero-only.
- **Reduced motion:** under `prefers-reduced-motion: reduce`, render one still frame and stop.
- **Speed** reads `--bg-speed` so it matches the UI motion tokens.
- **Libraries:** load from a pinned CDN version (e.g. `vanta@0.5.24`), never an unpinned URL.
- **This menu overrides other skills' background bans.** Some style skills (e.g. `design-taste-frontend`) discourage generative backgrounds for service businesses. That advice is about avoiding loud decoration. Satisfy its intent by tuning strength to the intensity level, not by dropping the background the user asked for.

---

## B. User's own artwork

Ask for or locate the file(s). Copy them into `site/assets/background/` so the site is self-contained. Then pick the matching type:

### Image (JPG, PNG, WebP, AVIF, SVG)
- Export or convert to **WebP or AVIF** with a JPG fallback. Target under ~400 KB for the largest size.
- Provide 2–3 sizes with `image-set()` or `<picture>`/`srcset` (e.g. 1280, 1920, 2560 wide).
- Use `background-size: cover` and pick `background-position` so the important part stays visible on phones. Check at 375px width.
- SVG art: inline it or reference it; colours can follow tokens via `currentColor` or CSS variables.
- Optional subtle motion (Level 2–3): a very slow scale or parallax on the image layer using `transform` only, disabled under reduced motion.

### Video (MP4, WebM, MOV)
- Re-encode to **MP4 (H.264) and WebM**, muted, no audio track, around 1080p, under ~4 MB for a loop. If `ffmpeg` is available:
  ```bash
  ffmpeg -i input.mov -an -vf "scale=1920:-2" -c:v libx264 -crf 26 -preset slow -movflags +faststart bg.mp4
  ffmpeg -i input.mov -an -vf "scale=1920:-2" -c:v libvpx-vp9 -crf 34 -b:v 0 bg.webm
  ffmpeg -i input.mov -vf "scale=1920:-2" -frames:v 1 bg-poster.jpg
  ```
- Markup: `<video autoplay muted loop playsinline preload="metadata" poster="bg-poster.jpg">` with both sources.
- **Reduced motion:** don't autoplay; show the poster. Also pause when the tab is hidden.
- On slow connections (`navigator.connection.saveData`) show the poster only.
- Provide a small visible pause button for any looping video longer than 5 seconds (WCAG 2.2.2).

### Code art (p5.js sketch, canvas or shader code the user wrote)
- Keep the user's algorithm; wrap it so it follows the shared rules above (token colours if they agree, fixed layer, DPR cap, visibility pause, reduced-motion still frame, `--bg-speed`).
- If it uses p5.js, load a pinned p5 version and use instance mode so it doesn't pollute globals.
- Don't "improve" their art without asking. Only change what is needed for performance, legibility, and accessibility, and list those changes in the report.

### Embed (Unicorn Studio, Spline, Rive, Lottie)
- Load the matching skill if there is one (`unicorn-studio`); otherwise follow the tool's official embed.
- Lazy-load it after the main content, and show a static poster image until it is ready and when reduced motion is on.

### Shared rules for own artwork
- **Respect the art's colours.** If the artwork clashes with the palette, adjust the palette's accent toward the artwork, not the other way round, and tell the user.
- **Legibility scrim:** add an overlay gradient using the background token at 40–80% opacity behind text areas, and verify AA contrast on the busiest part of the art.
- **Rights:** use only artwork the user owns or supplied. Don't pull images from the web as "their" artwork.
- **Record it** in `BRAND.md`: file names, what was converted, and the scrim strength.

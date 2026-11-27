---
name: branded-website
description: End-to-end workflow for building branded, trustworthy websites with advanced design, a brand-tuned background (chosen from 15 generative styles, or the user's own image, video, or code artwork), and polished animation. It coordinates other installed skills (brand, design-system, design-taste-frontend, algorithmic-art, landing-page, product-proof-saas, company-logos, build-awwwards-quality-sites, and MengTo's animation skills such as animation-systems, choreograph and gsap), then checks performance, mobile, and AI-slop. Use this skill whenever the user wants to build, design, or redesign a website, landing page, homepage, or marketing site for a brand, company, product, studio, or personal brand, especially when they mention branding, trust, credibility, premium or advanced design, style, animation, or a "wow" background, even if they don't name this skill.
---

# Branded Website

Build websites that look distinctive, feel alive, and still earn a visitor's trust.

The core idea: **impressive design and trust pull in opposite directions unless one brand drives every decision.** Generative backgrounds and rich motion can make a site look unserious if they ignore the brand. So this skill runs a fixed order where each step inherits from the one before:

**Brand → Design system → Taste → Background → Layout & trust → Animation → Checks**

Each step names the skill to load for it. Load that skill when you reach the step (not all at once). This file holds the rules that connect the steps; the individual skills hold the craft.

---

## Step 0 — Gather the brief

Before designing, get these answers. Pull them from the conversation or existing files first; ask the user only for what is missing, in one short message.

- **Who is the brand?** Name, what they do, who they serve.
- **Personality.** 3 adjectives (e.g. calm, precise, warm). This sets background and motion intensity.
- **Existing assets.** Logo, colors, fonts, brand guide, current website URL.
- **Background.** Does the user have their own artwork (image, video, code sketch, Unicorn Studio/Spline embed) or a preferred style (e.g. "mesh gradient", "particles", "static")? If not, the skill will choose one.
- **Goal of the site.** The one action a visitor should take (book a call, buy, sign up, contact).
- **Proof available.** Real clients, testimonials, numbers, case studies, certifications, product screenshots.
- **Stack.** Plain HTML/CSS/JS by default; React/Next.js/Tailwind if the project already uses them.

Never invent proof. If the user has no testimonials or stats, leave clearly marked placeholders (`[Client testimonial — replace]`) rather than fabricating names, quotes, or numbers. Fake proof destroys the trust the site exists to build.

---

## Step 1 — Brand foundation

**Load:** `brand`

Produce a short brand summary: positioning line, voice (3–4 rules with do/don't examples), personality adjectives, and the **intensity level** (see below). If the user already has a brand guide, extract it rather than reinventing it.

### Intensity level

Pick one. It controls the background and animation in later steps, so write it down explicitly.

| Level | Fits | Background | Motion | Max UI duration |
|---|---|---|---|---|
| **1 — Quiet** | Finance, legal, healthcare, B2B enterprise, government | Near-static, very low contrast, or a still render | Fades and small rises only, 150–300ms | **600ms** |
| **2 — Confident** | SaaS, consultancies, premium products, architecture | Slow drifting field, low contrast | Staggered reveals, hover lift/glow, 250–500ms | **800ms** |
| **3 — Expressive** | Creative agencies, studios, portfolios, launches, fashion | Bold generative piece, visible and reactive | Scroll choreography, 3D objects, cursor effects, 400–900ms | **1200ms** |

When unsure, go one level quieter. Restraint reads as confidence; over-animation reads as compensating.

**The max UI duration is a hard limit**, not a suggestion. It covers every `transition` and `animation` on interface elements: reveals, hovers, line draws, counters, menus. Add the stagger too: the *last* item in a staggered group must finish within the limit (so a 3-step line draw at Level 1 is about 3 × 180ms, not 3 × 500ms). Visitors read slow interface motion as sluggishness, and on calm brands it competes with the message. The only exceptions are ambient loops that are not tied to an interaction (the background, a slow breathing glow); those may run longer, but still respect reduced motion.

## Step 2 — Design system

**Load:** `design-system`

Turn the brand into tokens as CSS custom properties: primitive → semantic → component. At minimum:

- Colors: background, surface, text, muted text, border, primary accent, one secondary accent. Check text contrast meets WCAG AA (4.5:1 body, 3:1 large text).
- Type scale, font families, line heights.
- Spacing scale, radii, shadows.
- **Motion tokens** (shared by the background and the UI animation, so the whole page moves with one rhythm). Example for Level 2:

```css
:root {
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --dur-fast: 180ms;
  --dur-base: 320ms;
  --dur-slow: 560ms;
  --dur-max: 800ms;  /* hard limit for this level */
  --stagger: 60ms;
  --bg-speed: 1; /* multiplier the generative background reads */
}
```

Scale the durations to the intensity level, and add a `--dur-max` token set to that level's max UI duration (600ms / 800ms / 1200ms). Write every UI duration as a token or a `calc()` of tokens so nothing can drift past the limit unnoticed.

If the brand has no visual identity yet, use `ui-ux-pro-max` to shortlist palettes and font pairings before locking tokens.

## Step 3 — Taste pass

**Load:** `design-taste-frontend`

Refine the tokens and pick the art direction: typography personality, layout rhythm, use of whitespace, imagery style. The taste skill must work *within* the brand tokens. If it wants a different color or font, change the token, not a one-off value, so the system stays consistent.

For Level 2–3 sites, also read `build-awwwards-quality-sites` for hero composition and art direction.

## Step 4 — Background

**Read:** `references/backgrounds.md`. It has the full menu of 15 background styles (with the skill to load for each) and the instructions for using the user's own artwork.

Choose in this order:

1. **User's own artwork** (image, video, code art, or embed) → follow Part B of the reference: optimise the files, add a legibility scrim, provide a still fallback. Their art always wins over a generated one.
2. **User named a style** → use that row of the menu and tune its strength to the intensity level.
3. **Otherwise** → pick from the menu by intensity level and brand personality. The default is `anthropic-skills:algorithmic-art` with an algorithm derived from the personality adjectives (e.g. "precise" → ordered flow lines; "warm" → soft organic noise; "bold" → high-energy particles), because an invented algorithm is the most brand-specific option.

Whatever the choice, expose the **standard settings** from the reference: the `--bg-*` tokens in `tokens.css` (speed, intensity, colours, scrim) and the `BG_CONFIG` block at the top of `background.js` (style, source, scope, density, interactive, maxFps). That way the user can retune or swap the background later without touching drawing code.

The background is an expression of the brand, not decoration, and it follows the shared rules in the reference: token colours, content stays legible, fixed behind content, pauses when the tab is hidden, a still frame under reduced motion, and speed from `--bg-speed`.

Level 1: a still render, barely moving texture, or a plain CSS gradient (menu row 15) is often best. Level 3: the background can respond to cursor or scroll.

If another loaded skill (such as `design-taste-frontend`) discourages generative backgrounds, the menu in this skill takes precedence: honour that advice's intent by keeping the background quiet, not by removing it. Record the choice and the reason in `BRAND.md`.

## Step 5 — Layout and trust

**Load:** `landing-page` for structure and copy. Add `product-proof-saas` when the brand sells software or a product with a UI. Add `company-logos` for real client/partner logos.

Trust comes from clarity and evidence. Build these in:

- **Hero:** say plainly what the brand does and for whom in one line, plus one primary call to action. A visitor should understand the offer in 5 seconds.
- **Proof near the top:** client logos, a real number, or a product shot, right below the hero.
- **Specifics over adjectives:** "Cut onboarding from 3 weeks to 4 days" beats "Revolutionary solutions."
- **Real people:** team, founder, or named testimonials (only real ones; placeholders otherwise).
- **Reachability:** visible contact, location or company details, and clear pricing or "how it works."
- **Consistent voice** from Step 1 across every headline and button.
- **Accessibility:** semantic HTML, alt text, keyboard focus states, AA contrast.

See `references/trust-checklist.md` for the full checklist.

## Step 6 — Animation

Load `animation-systems` first for the motion principles. Then pick the specific skills below that match the intensity level. Every animation uses the Step 2 motion tokens.

| Need | Skill |
|---|---|
| A group moving as one (hero entrance, card grid) | `choreograph` |
| A single interaction (button press, card hover, modal) | `animate` |
| Elements revealing on scroll | `animation-on-scroll` (simple) or `gsap` (timelines, ScrollTrigger) |
| Headlines revealing | `staggered-word-reveal` (Level 2) or `masked-reveal` (Level 3) |
| Card hover lighting | `gradient-border-flashlight` (Level 2–3) |
| Image hover reveal | `reveal-hover-effect` (Level 3) |
| 3D objects inside cards | `3d-feature-objects` (Level 3) |

Motion rules:

- Every animation has a purpose: guide attention, give feedback, or show relationships. If it does none, drop it.
- Animate only `transform` and `opacity` (and `filter` sparingly).
- Never delay the main message: hero text is readable within about 600ms.
- Honor `prefers-reduced-motion`: replace movement with instant or opacity-only changes.
- One scroll engine at most (GSAP ScrollTrigger or Lenis, not several).

## Step 7 — Checks

This step is required, every time. In testing, builds that applied these rules "by hand" instead of loading the skills shipped animations twice as long as allowed. Each check exists because it catches things that look fine in code but break for real visitors, so load each skill with the Skill tool rather than relying on memory of what it says.

Run all of these, in order:

1. **Motion script:** `python3 <this-skill-dir>/scripts/check_motion.py site/` checks every CSS duration (plus delays) against `--dur-max`, plus reduced-motion and the background's tab-hidden pause. Fix every FAIL and run it again until it exits clean. Review JS-driven timings (GSAP, Web Animations) by hand against the same limit.
2. **Load `animation-performance`:** only `transform`/`opacity` animate, the background stays within the frame budget, nothing causes layout thrash.
3. **Load `mobile-native`:** at 375px, no horizontal scroll, tap targets at least 44px, no hover-only content, no 100vh bug, inputs don't zoom the page.
4. **Load `audit-ai-design-slop`:** remove generic patterns (default gradients, empty buzzwords, cookie-cutter sections).
5. **Trust checklist:** go through `references/trust-checklist.md` item by item.
6. **Render it:** open the site in a browser (serve it over `http://localhost` if `file://` doesn't load the CSS/JS), check the console for errors, and take screenshots at desktop and 375px widths.

Fix what the checks find, then report to the user with a **checks table**: one row per check above, with PASS/FIXED/FAIL and a one-line note. A check that was skipped is reported as SKIPPED with the reason, never left out. Then cover what was built, the intensity level and background chosen and why, which placeholders need real content, and the screenshots.

---

## Output

Unless the project already has a structure, produce:

```
site/
├── index.html
├── styles/tokens.css      # design system tokens incl. motion
├── styles/main.css
├── assets/background/     # user's own artwork + posters (if supplied)
├── scripts/background.js  # background (generated, or wrapper for own art)
├── scripts/motion.js      # UI animation
└── BRAND.md               # brand summary, voice rules, intensity level
```

`BRAND.md` lets future pages and future sessions stay on-brand without re-deriving everything.

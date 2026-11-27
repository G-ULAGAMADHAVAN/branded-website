# Trust checklist

Run this in Step 5 while building and again in Step 7 before finishing. Each item exists because visitors use it, often unconsciously, to decide whether a site is legitimate.

## Clarity
- [ ] Hero states what the brand does and for whom in one sentence.
- [ ] One primary call to action, repeated consistently (same wording, same color).
- [ ] Navigation has 5 or fewer top-level items with plain labels.
- [ ] No jargon or empty superlatives ("world-class", "revolutionary", "cutting-edge") without evidence next to them.

## Evidence
- [ ] Proof appears within the first two screens (logos, metric, product shot, or testimonial).
- [ ] Testimonials have a name, role, and company, and ideally a photo.
- [ ] Numbers are specific and sourced ("212 clinics since 2019", not "hundreds of clients").
- [ ] Case studies or examples show real outcomes.
- [ ] Nothing is fabricated. Missing proof is a visible placeholder for the user to fill.

## Reachability and legitimacy
- [ ] Contact method visible (email, form, phone, or booking link).
- [ ] Company details: location, legal name, or registration where relevant.
- [ ] About or team section with real people.
- [ ] Pricing shown, or a clear "how it works / what happens next."
- [ ] Footer has privacy policy and terms links (placeholders if not provided).
- [ ] Working social or external profile links (or omitted, never dead `#` links).

## Craft signals
- [ ] Consistent spacing, type scale, and colors from the tokens; no one-off values.
- [ ] Brand voice matches across headlines, buttons, and microcopy.
- [ ] Images are sharp and correctly sized; no stretched logos.
- [ ] Favicon and page `<title>` set; meta description and Open Graph image set.
- [ ] No console errors, broken images, or layout shift on load.

## Accessibility (also a trust signal)
- [ ] Text contrast at least 4.5:1 (body) and 3:1 (large), including over the background.
- [ ] All interactive elements reachable by keyboard with a visible focus state.
- [ ] Images have meaningful alt text; decorative ones use `alt=""`.
- [ ] `prefers-reduced-motion` respected by the background and every animation.
- [ ] Semantic landmarks: `header`, `nav`, `main`, `footer`, one `h1`.

## Performance
- [ ] First meaningful content visible quickly; the generative background never blocks it.
- [ ] Background pauses when the tab is hidden.
- [ ] Fonts preloaded or use `font-display: swap`.

# Design Slop Kill List

Shared reference for design-consultation, design-html, and design-review.

Purpose: these are the *known* shelves. Per the theory doc, a blocklist alone rotates the
shelf rather than leaving it — so this list is a detection aid, not the whole defence.

**This is a provenance gate, not a hard blacklist.** Listed items are auto-rejected UNLESS
literal domain, brand, or researched provenance justifies them: a radio-engineering product
may say "signal"; a design studio is a studio; an archive app has an archive. The exception
must be stated explicitly with its provenance — silence means rejected. Anything
*recognisable as a genre with no domain justification* is rejected by the first-idea discard
even if it is not listed here.

This edition (rewritten after a fresh research pass) adds: a dedicated Claude-specific section,
a DOM/CSS pattern section built from an actual measured study of AI-generated landing pages,
and icon/imagery/motion/copy sections that weren't previously covered. Some items are flat rules,
not provenance-gated — see each section for which applies.

## Rule zero: fonts are always researched

- Typeface selection is a research task, never a recall task. Search the domain's actual
  typographic vernacular before proposing anything.
- **Almost never use a Google Font for H1/H2.** Display type is the single loudest signature
  of a design; pulling it from the same free library every LLM samples from guarantees
  sameness. Prefer: licensed/commercial faces the user owns, self-hosted foundry faces
  (with user confirmation), system-stack strategies used deliberately, or — where budget is
  zero — a Google/free font chosen *from domain research* and justified by provenance, never
  from this model's memory.
- **Self-contained HTML fallback (design-html).** Artifacts can't load external fonts behind
  a strict CSP and shouldn't add dependencies. Order of preference: user-supplied font files →
  a deliberate custom system stack → no external font without user approval. Do NOT fall back
  to Inter/Roboto by inertia. Less-common pre-installed faces make distinct stacks with zero
  dependencies, e.g. serifs: `Charter, 'Iowan Old Style', 'Palatino Linotype', Georgia, serif`
  or `Didot, 'Bodoni MT', 'URW Palladio L', serif`; sans: `Optima, Candara, 'Gill Sans',
  'Segoe UI', sans-serif` or `'Trebuchet MS', Verdana, sans-serif`. Pick the stack from the
  domain research like any other choice.
- Body text is lower risk; a quiet, well-set body face is acceptable. The kill list below
  still applies.
- **No joke or novelty fonts, ever, no exception.** Comic Sans, Papyrus, Curlz MT, Segoe Print,
  Bradley Hand, "Marker Felt," or anything filling that role as a stand-in for "casual" or
  "handwritten." This is a flat rule, not provenance-gated — it recurred across nearly every
  round of testing regardless of which other mechanism was in play, which means it's a base
  habit, not a style choice that can ever be justified by domain fit.

## Kill list: words and naming devices

Copy, direction names, section labels, and UI microcopy. Auto-reject as *vibe words*; permitted
only when the word is the product's literal domain vocabulary (per the provenance gate above):

- **signal** (any use: "signal over noise", "signal locked", direction named Signal)
- elevate, elevated
- seamless, effortless, frictionless
- crafted, handcrafted, thoughtfully designed, considered, intentional
- curated, curation
- delve, leverage, empower, unlock, unleash, supercharge, transformative
- quiet/quietly (as brand adjective), calm (as aesthetic label), "operationally calm"
- clarity, precision (as brand nouns)
- "not just X, but Y" constructions
- "where X meets Y"
- "Built for [audience]", "Your all-in-one [thing]", "Scale without limits"
- studio, atelier, foundry (as vibe words for non-studios)
- manifest, ledger, index, archive, dispatch, field notes, dossier (the faux-document shelf)
- ecosystem, landscape, robust, game-changer, boasts, vibrant, nestled

## Kill list: copy patterns (beyond single words)

- Aspirational, nonspecific headlines that could describe any company on earth: "Build the
  future of work," "We believe in delivering exceptional solutions that drive meaningful
  results."
- The formula: [adjective] + [noun] + "that helps you" + [verb], repeated per feature.
- Hedging language: "may help you," "can potentially," alongside generic superlatives:
  "best-in-class," "cutting-edge," "world-class."
- Hallucinated-feeling testimonials: first-name + last-initial ("Sarah M., Marketing
  Director"), no company name, no photo, no way to verify — auto-reject as placeholder-feeling
  even when the person is real; use full names and real, checkable attribution instead.
- For a deeper pass on writing-level tells (not just design), hand off to the `good-voice`
  skill rather than duplicating its list here.

## Kill list: page structure

- **The seven-section waterfall**: Hero → Features → Testimonials → Pricing → FAQ → CTA →
  Footer, each section padded identically (`py-20`/`py-24`) — the default full-page shape
  nearly every AI page-builder produces when not otherwise directed
- **Badge → H1 → H2(subtitle) → CTA-pair** as the exact, unvaried hero skeleton
- Three-column grid used for *everything* — features, pricing, testimonials — not just one
  of them; equal-width (`1fr 1fr 1fr`) with zero asymmetrical breaks anywhere on the page
- A glassmorphism navbar that starts fully transparent and blurs to frosted on scroll,
  applied because it's the default, not because the brand calls for it
- Missing `text-wrap: balance` on headings (they're left to break wherever the browser
  happens to wrap them) — a legitimate absence-tell alongside the motion/hover absences above

## Kill list: decorative devices

- Catalogue/spec numbers: "N°01", "01 / 03", "OWN-01", "ref. 88214-A", fake form numbers
- Uppercase eyebrow labels, especially with a dot prefix or trailing hairline
- Badge/pill sitting directly above an H1 (near-universal AI-generated-hero tell)
- "EST. 20XX" badges on products that aren't heritage brands
- Rubber stamps, "APPROVED/CLEARED" stamps, passport/customs motifs
- Tape decks, cassettes, radio dials, VU meters, terminal/CRT chrome (retro-skeuomorphic shelf)
- Monospace used as decoration on non-technical products
- Bento grids as default composition; six-accent-hue bentos
- Stacked/staggered image collages; a dozen entrance animations on load
- Identical shadow on every element; hairline border + wide diffuse shadow combo
- **A single-side coloured border on a rounded card** — measured as one of the single most
  reliable tells of AI-generated UI in a real study of live sites (see Sources)
- Over-rounding (24px+ radii on small cards); a uniform border-radius applied to every
  element with zero variation (a flat, unvaried 16px shows up often enough to be its own tell)
- Gradient text headlines
- Dark hero with coloured glow behind it; large colour glows/box-shadows used as ambient decor
- Numbered "1 → 2 → 3" step sequences used as the default explainer format
- Horizontal stat-banner rows ("10k+ users · 99.9% uptime · 24/7 support") with no source
- Emoji used as sidebar/nav icons in place of a real icon set
- All-caps section labels/headings as a blanket formatting habit, not a deliberate choice
- Identically-sized feature cards, each with an icon centred on top, three or four across
- **Terminal-window mockup**: dark rounded rectangle with three coloured traffic-light dots
  (red/yellow/green), used purely as decoration on non-terminal, non-dev-tool content
- Logo cloud of grayscale "trusted by" client marks with no real client relationship behind it
- Stat-tile row of unsourced round numbers ("10M+ users", "99.9% uptime") used as instant
  credibility rather than a reported figure
- `hover:scale-105` as the reflexive hover treatment on every card/button, with no `:active`
  state defined at all — the scale-up is the tell as much as the missing press feedback

## Kill list: icon libraries

- Lucide and Feather (Lucide is a fork of Feather) have become the default thin-line icon set
  baked into nearly every AI-generated component and starter kit — recognisable specifically
  *because* it's the safe default, not because it's wrong on its own merits. Treat reaching for
  it unprompted the same as reaching for Inter: research whether the product's domain actually
  calls for a thin-line icon language before defaulting to it.

## Kill list: imagery

- Stock photography of "a diverse group of people looking at a laptop in an impossibly
  well-lit office"
- AI-generated illustration with a "slightly too smooth, slightly too symmetrical, plastic"
  quality — ask whether an illustration is needed at all before generating a placeholder one
- Abstract floating 3D blobs/gradients as generic hero decoration with no connection to the
  product's actual subject matter

## Kill list: motion

- A single generic fade-in/slide-up applied uniformly to every element on load, with no
  variation or purpose
- Buttons and interactive elements that snap state instantly instead of easing — the absence
  of any transition is as much a tell as an over-applied one
- Hover/focus states that exist in markup but provide no visible feedback

## Kill list: fonts

Auto-reject for H1/H2 and brand display use (many are fine faces — they are dead from
overuse in generated design):

- **Fraunces** (the number-one tell)
- **Inter, Inter Tight** — specifically flagged as "used for everything, especially the
  centred hero headline" in a measured study of AI-generated sites; the most common single
  font tell across all AI coding tools, not just this model
- Space Grotesk, Space Mono
- Playfair Display
- Poppins, Montserrat, Raleway, Outfit, Sora, DM Sans, Plus Jakarta Sans, Manrope, Lexend
- Roboto, Open Sans, Lato, Work Sans
- Bebas Neue, Archivo Black, Oswald
- Lora, Crimson Pro/Text, Libre Baskerville, Cormorant (the "tasteful serif" shelf)
- IBM Plex family as a vibe (fine when the product genuinely warrants technical register)
- JetBrains Mono / Fira Code outside actual code display
- Bricolage Grotesque
- Courier New / 'typewriter' faces as retro decoration
- **The specific default-pairing shelf**: Space Grotesk + Instrument Serif + Geist as a combo,
  or any pairing that drops a single italicised serif word into an otherwise all-sans page as
  a "sophisticated" accent — both are recognisable as generated defaults on their own now
- **The anti-slop shelf is also a shelf**: Satoshi, Clash Display, Cabinet Grotesk, General
  Sans, Switzer, Syne — these are what every "avoid Inter" guide recommends, so they are the
  second-order default. Reject unless domain research independently lands there.

## Kill list: colours

- Purple/indigo anything: #6366f1, #7c3aed, #8b5cf6, purple-to-blue gradients in heroes,
  CTAs, or accents. This specific lavender-purple is documented as leaking directly out of a
  single popular UI library's default accent colour, then propagating into nearly all
  AI-generated interfaces regardless of model — the most recognisable colour tell that exists.
- Emerald green (#10b981-ish) as the fallback accent when indigo is banned
- Dark navy/near-black ground + single neon/acid accent + glow (dark-SaaS shelf); grey body
  text on a dark background that fails contrast, paired with all-caps labels, is its own
  sub-variant of this same tell
- Warm-to-indigo gradient headlines
- Paper/parchment tints + oxblood/rust stamp red (faux-document shelf)
- Any palette described by genre ("editorial", "premium", "retro") rather than derived from
  the domain
- **Neobrutalist reflex**: electric yellow on black/white as the automatic "anti-slop"
  alternative once indigo is banned — becoming its own recognisable shelf, not a genuine
  escape from genericness

### Claude-specific tells

These are documented specifically as *this model's* default aesthetic — worth calling out on
their own because "avoid generic AI slop" guidance elsewhere online is often tuned to other
tools' tells (purple/Inter/glassmorphism) and won't catch these:

- **Warm cream/parchment ground, roughly `#f0` to `#faf9f5`-ish** — describe it as a range,
  not an exact hex match, since a colour a few digits off the "banned" value still reads as
  the same tell. This is documented as this model's own brand background tone (its actual
  product UI runs close to `#F0ECE0`/`#F4F1EA`), and it leaks into generated output by default
  the same way Tailwind's indigo leaked into everyone else's.
- **Terracotta/rust/clay as the accent colour** paired with that cream ground — this specific
  combination (cream + terracotta) is documented as one of three dominant clusters AI-generated
  design currently falls into, and is the one most associated with this model specifically.
- **A slab-serif or high-contrast serif display face over a humanist sans body** as the
  default pairing for anything "editorial" — mirrors this model's own actual brand typography
  (a serif display over a humanist sans body/UI face), which means reaching for that exact
  pairing without domain justification reads as house style, not a considered choice.
- **Muted sage/olive-grey neutral + soft-bordered rounded card rows** — a quieter, less
  saturated cousin of the cream-palette tell; shows up especially in "calm dashboard" and
  "personal tool" briefs. Treat it as the same cluster as the cream/terracotta entry above,
  not a separate safe alternative.
- Minimal chrome with no shadows, hairline borders only, and content that "fades into the
  page" — a restrained, quiet register that's a legitimate choice on its own, but is this
  model's own default restraint register, so it needs the same domain-provenance check as any
  louder default before it's used unexamined.

## How the skills use this list

1. Provenance gate: listed items reach the user only with an explicit domain/brand/research
   justification stated alongside them; otherwise auto-rejected at every stage. Flat rules
   (joke fonts) are the exception — no justification clears those.
2. Detection training: these are worked examples of what "a nameable shelf" looks like for
   the first-idea discard — the discard must also catch clusters not yet on this list.
3. design-review: matches are `Off-the-shelf` findings with graded severity — driven by
   prominence, repetition, and whether the item drives the concept. Inter body text: Low.
   A direction whose whole identity is a listed shelf: High.
4. Programmatic enforcement where feasible: several of the layout/DOM items above (coloured
   left border on a card, uniform border-radius, badge-above-H1, all-caps labels) were
   originally identified via a deterministic Playwright/DOM scoring pass, not visual judgement
   — meaning they're checkable by script (computed styles, DOM structure), not just by eye.
   Prefer a script check over model self-checking wherever one of these is scriptable.
5. Living document: when a new cluster is spotted (in the wild or in our own output), add it.

Path note: this file lives at the skills repo root. Each SKILL.md references it as
`references/design-slop-kill-list.md` from within its own skill directory — copy this file
into each skill's `references/` folder when it changes, rather than pointing back at root.

## Sources

**Note on source concentration**: a 2026 research pass pulling additions into this edition
found the bulk of quantitative claims (percentages like "34% of AI sites use blue-600") trace
to a single vendor's self-published, non-peer-reviewed study (sailop.com), which sells tooling
that detects the very patterns it counts. Treat those percentages as one vendor's directional
signal, not established fact — the underlying pattern (e.g. "blue/indigo is overused") is
corroborated elsewhere and stays in this list; the specific numbers should not be repeated to
users as measured fact.

- AI Design Slop: 16 Patterns That Out Your App as Vibe-Coded (measured study of 1,590 Show HN
  landing pages, scored by deterministic DOM/CSS check) —
  <https://www.developersdigest.tech/blog/ai-design-slop-and-how-to-spot-it>
- AI Slop Web Design: Complete Guide to Spotting and Fixing Generic Websites —
  <https://www.925studios.co/blog/ai-slop-web-design-guide>
- AI design slop: the tells — <https://solodesign.cc/blog/ai-design-slop-the-tells/>
- Why Your AI Keeps Building the Same Purple Gradient Website (Tailwind indigo-500 origin) —
  <https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website>
- awesome-claude-design (aesthetic families, cream/terracotta/serif documentation) —
  <https://github.com/rohitg00/awesome-claude-design>
- Claude Brand Color Palette — <https://mobbin.com/colors/brand/claude>
- Prompting for frontend aesthetics (Claude Cookbook) —
  <https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics>
- Why AI Design Looks Generic (and How to Fix It) —
  <https://superdesign.dev/blog/why-ai-design-looks-generic>
- Signs of AI slop in writing — <https://www.paralect.com/blog/signs-of-ai-slop-in-writing>
- AI writing tells + word blacklist — <https://www.oliviacal.com/post/ai-writing-tells>
- Observed failure case: artifact 559e2534 (card-grid palettes → Courier/stamp/tape-deck/dial
  rotation)

# UX Principles: How Users Actually Behave

Observed behaviour, not preferences. Apply before, during, and after every design
decision. Consolidated from Krug's usability laws and billboard-design thinking —
these are the constraints that keep a "unique" direction from being unusable.

## The three laws of usability

1. **Don't make me think.** Every page should be self-evident. If a user stops to think
   "What do I click?" or "What does this mean?", the design has failed.
   Self-evident > self-explanatory > requires explanation.
2. **Clicks don't matter, thinking does.** Three mindless, unambiguous clicks beat one
   click that requires thought. Each step should feel like an obvious choice, not a puzzle.
3. **Omit, then omit again.** Cut half the words on each page, then cut half of what's left.
   Happy talk and instructions must die. If they need reading, the design has failed.

## How users actually behave

- **They scan, they don't read.** Design for scanning: visual hierarchy (prominence =
  importance), clearly defined areas, headings, bullet lists, highlighted key terms.
  Billboards at 60 mph, not brochures to study.
- **They satisfice.** They pick the first reasonable option, not the best. Make the right
  choice the most visible choice.
- **They muddle through.** They wing it. Once something works — however badly — they stick
  to it and never seek the "right" way.
- **They don't read instructions.** They dive in. Guidance must be brief, timely, and
  unavoidable or it won't be seen.

## Billboard design for interfaces

- **Use conventions.** Logo top-left, nav top/left, search = magnifying glass. Don't
  innovate on navigation to be clever — only when you KNOW you have a better idea. Web
  conventions let people identify logo, nav, search, and content across languages.
- **Visual hierarchy is everything.** Related things grouped, nested things contained, more
  important = more prominent. If everything shouts, nothing is heard. Treat everything as
  visual noise, guilty until proven innocent.
- **Make clickable things obviously clickable.** No relying on hover for discoverability
  (mobile has none). Shape, location, colour, underlining must signal clickability without
  interaction.
- **Eliminate noise.** Three sources: shouting (too many things competing), disorganisation
  (illogical order), clutter (too much stuff). Fix by removal, not addition.
- **Clarity trumps consistency.** If making something significantly clearer costs a little
  consistency, choose clarity every time.

## Navigation as wayfinding

Users have no sense of scale, direction, or location. Navigation must always answer: What
site is this? What page am I on? What are the major sections? What are my options here?
Where am I? How do I search?

Persistent nav on every page. Breadcrumbs for deep hierarchies. Current section visually
indicated. **The trunk test:** cover everything except the navigation — you should still
know what site this is, what page you're on, and the major sections. If not, nav has failed.

## The goodwill reservoir

Users start with goodwill; every friction point depletes it.

- **Deplete faster:** hiding what users want (pricing, contact, shipping); punishing users
  for not doing things your way (rigid input formats); asking for unnecessary info; putting
  sizzle in the way (splash screens, forced tours, interstitials); sloppy appearance.
- **Replenish:** know what users want and make it obvious; tell them what they want upfront;
  save them steps; make error recovery easy; when in doubt, apologise.

## Mobile: same rules, higher stakes

Everything above applies more so. Real estate is scarce, but never trade usability for
space. Affordances must be VISIBLE — no cursor means no hover-to-discover. Touch targets
44px minimum. Flat design can strip the visual cues that signal interactivity. Prioritise
ruthlessly: urgent things close at hand, everything else a few taps away on an obvious path.

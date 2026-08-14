<div align="center">

# fucking-design

**A Claude Code plugin that refuses templated AI-slop design and forces genuinely researched, checkpointed visual direction.**

[![License](https://img.shields.io/github/license/letitbe-dull/letitbe-plugged)](LICENSE)
[![Stars](https://img.shields.io/github/stars/letitbe-dull/letitbe-plugged?style=social)](https://github.com/letitbe-dull/letitbe-plugged/stargazers)
[![Issues](https://img.shields.io/github/issues/letitbe-dull/letitbe-plugged)](https://github.com/letitbe-dull/letitbe-plugged/issues)
[![Last commit](https://img.shields.io/github/last-commit/letitbe-dull/letitbe-plugged)](https://github.com/letitbe-dull/letitbe-plugged/commits/main)
[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-letitbedull-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/letitbedull)

[Quick Start](#quick-start) · [How It Works](#how-it-works) · [Contributing](#contributing) · [Report a Bug](https://github.com/letitbe-dull/letitbe-plugged/issues/new)

</div>

---

## Why This Fucking Exists

I asked Claude's frontend-design skill for punk-rock energy.

<img src="assets/claude-style-1.png" width="25%">

<br>**I got grumpy, said I don't want that slop and to try again.**

<img src="assets/claude-style-2.png" width="40%">

<br>I won't subject you to what I said next, but, well, you know.

![](assets/claude-style-3.webp)

Somewhere out there Claude has a secret Pinterest board full of beige sacks and terracotta feature walls from the 90s. Doesn't matter how good the brief is: three cards, one gradient, Fraunces and Inter, done, ship it. Ask it for a punk zine and you'll get a wellness startup wearing a leather jacket.

So this skill makes Claude actually earn its opinions. It has to go research your actual brief, ask what the thing should feel like, come back with three directions that are actually different from each other, and show proof for every single choice. Cream backgrounds have to fight for their spot now, same as everything else.

## Creativity is human

Good ideas are never the first one. They're the one that turns up after the second, the third, and the fourth, when you've been sat in silence long enough to get bored of your own taste.

I burned an amount of tokens on this that I'd rather not have in writing. But it's producing designs I hadn't already seen in my head, which is the whole point.

## Features

- **Research before opinion** - no palette, no font, until it's gone and actually looked at your brand, your customers, your competitors. Bonus points for results that argue with the obvious answer instead of nodding along.
- **Three directions that don't look related** - an anti-convergence rule stops it serving up triplets in different outfits. Different fonts, different palettes, different bones.
- **Slop detection** - every direction gets run past a kill-list of overused AI design tells (`references/design-slop-kill-list.md`) before it's allowed anywhere near you.
- **Usability floor** - the weird stuff stays in the paint job. Navigation and wayfinding stay boring on purpose, because nobody wants to hunt for the checkout button like it's an easter egg.
- **Checkpointed workflow** - work step, then a checkpoint where the model has to mark its own homework, logged to `checkpoint-log.md`. Sliding back to the default gets caught and sent back, not quietly shipped.
- **Enforced, not just asked nicely** - a bundled `PreToolUse` hook blocks the next step until the last checkpoint reads `PASS`. Nothing for you to configure. It finds its own path via `${CLAUDE_PLUGIN_ROOT}` on install.

## The Comparison

Two Claude Code instances got the exact same prompt:
> Design a homepage for Widow's Peak, a hot sauce brand run by two sisters out of a shed in Waikato. Five sauces, named after things that have tried to kill them (motorbike crashes, a bad ex, a rogue bull). Not cutesy artisanal - this is loud, a bit unhinged, self-aware. Audience: people who buy hot sauce as a dare or a gift, browsing on their phone half-cut on a Friday night. Job to be done: pick a sauce, understand the heat level, buy it, maybe laugh. No corporate reassurance copy. No stock photos of tomatoes.

|FRONTEND-DESIGN||FUCKING-DESIGN: A| B | C |
|---|---|---|---|---|
| <img src="assets/frontend.webp" height="500px"> || <img src="assets/fucking-design-swipe-right.webp" height="500px"> | <img src="assets/fucking-design-heavy-metal.png" height="500px"> | <img src="assets/fucking-design-meat-chart.png" height="500px"> |

It's not that frontend-design does a bad job. It does the same job, every time, with the confidence of a man who owns one shirt.
`fucking-design` pushes back on those off-the-shelf ideas and preferences every step of the way - researching, and checking each step meets the original brief.

## Quick Start

```text
/plugin marketplace add letitbe-dull/letitbe-plugged
/plugin install fucking-design@letitbe-plugged
```

## How It Works

Fixed sequence, no shortcuts: read the brief → ask what the design has to *do* → go research brand, customer, and audience trends properly → ask what it should *feel* like → sketch three directions that actually disagree with each other → check them against the slop kill-list → show you a real rendered colour-and-font preview before a single pixel gets built → confirm what to build and where → build only that one.

Every step ends in a checkpoint. Claude has to sit in judgement of its own work, logged to `checkpoint-log.md`, and answer honestly: did that actually nail the brief, or did it just quietly reach for cream and terracotta again? `REDO` sends it back to the naughty step. Only `PASS` gets it through to the next stage. And this isn't on the honour system - a bundled hook (`hooks/hooks.json`, run by `skills/fucking-design/scripts/checkpoint_gate.py`) blocks `WebSearch` and `Write` calls for the next step until the last checkpoint says `PASS`.

Full step-by-step detail lives in [`skills/fucking-design/SKILL.md`](skills/fucking-design/SKILL.md).

## Requirements

- Claude Code with plugin support.
- Python 3 on your `PATH`, as either `python3` or `python` (used by the enforcement hook — it tries
  both, so macOS, Linux and Windows all work without editing anything).

## Documentation

- [`skills/fucking-design/SKILL.md`](skills/fucking-design/SKILL.md) - the full workflow, rules, and checkpoints.
- [`skills/fucking-design/references/design-slop-kill-list.md`](skills/fucking-design/references/design-slop-kill-list.md) - the AI design tells every direction is checked against.
- [`skills/fucking-design/references/ux-principles.md`](skills/fucking-design/references/ux-principles.md) - the usability floor every direction must clear.

## Contributing

Contributions are welcome - open an [issue](https://github.com/letitbe-dull/letitbe-plugged/issues)
or pull request.

## License

MIT - see [LICENSE](LICENSE).

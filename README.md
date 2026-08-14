<div align="center">

# letitbe-plugged

**A Claude Code plugin marketplace. Small, opinionated plugins that lessen how often I swear at Claude.**

[![License](https://img.shields.io/github/license/letitbe-dull/letitbe-plugged)](LICENSE)
[![Stars](https://img.shields.io/github/stars/letitbe-dull/letitbe-plugged?style=social)](https://github.com/letitbe-dull/letitbe-plugged/stargazers)
[![Issues](https://img.shields.io/github/issues/letitbe-dull/letitbe-plugged)](https://github.com/letitbe-dull/letitbe-plugged/issues)
[![Last commit](https://img.shields.io/github/last-commit/letitbe-dull/letitbe-plugged)](https://github.com/letitbe-dull/letitbe-plugged/commits/main)
[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-letitbedull-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/letitbedull)

[Quick Start](#quick-start) · [Plugins](#plugins) · [Contributing](#contributing) · [Report a Bug](https://github.com/letitbe-dull/letitbe-plugged/issues/new)

</div>

---

## Quick Start

Add the marketplace once, then install whatever you want from it.

```text
/plugin marketplace add letitbe-dull/letitbe-plugged
/plugin install fucking-design@letitbe-plugged
```

## Plugins

| Plugin | What it does |
|---|---|
| [`fucking-design`](plugins/fucking-design) | Refuses templated AI-slop design. Makes Claude research the brief, produce three genuinely different directions, and pass a checkpoint before it's allowed to build. A bundled `PreToolUse` hook enforces that rather than asking nicely. |

## Repository Layout

```text
.claude-plugin/marketplace.json   marketplace manifest (lists every plugin)
plugins/<name>/                   one directory per plugin
  .claude-plugin/plugin.json      plugin manifest
  skills/                         skills the plugin ships
  hooks/                          hooks the plugin ships
  README.md                       plugin docs
```

## Requirements

- Claude Code with plugin support.
- Plugins may have their own requirements — check the plugin's README. `fucking-design` needs Python 3 on your `PATH`, as either `python3` or `python`.

## Contributing

Contributions are welcome — open an [issue](https://github.com/letitbe-dull/letitbe-plugged/issues) or a pull request.

## License

MIT — see [LICENSE](LICENSE).

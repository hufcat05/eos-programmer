# Changelog

Notable changes to Eos Programmer. Phase-by-phase development history is in
[PROGRESS.md](PROGRESS.md).

## 0.1.2 — 2026-12-22

**The project has its icon.** The owner's artwork (a robot under three
stage-light beams) replaces the generated placeholder. Nothing else changed.

- `assets/icon.svg` is the source; `assets/icon.png` and the plugin icon
  `.claude-plugin/icon.png` are 512 px renders of it.
- `assets/social-preview.png` is a 1280 x 640 card for link previews.
- The README shows the icon at the top.

## 0.1.1 — 2026-12-22

**Renamed to Eos Programmer** (`eos-programmer`). The project shipped v0.1.0
one day earlier as Standby LX; the owner wanted the console named in the
project's own name. Nothing else changed.

- The plugin, the marketplace, the package and the server are now
  `eos-programmer`. Install with
  `/plugin install eos-programmer --marketplace hufcat05/eos-programmer`
  or the one-line installers in the README.
- New commands `eos-programmer` and `eos-programmer-http`. The one-day
  `standby-lx` commands are gone; `eos-mcp-stdio` and `eos-mcp-http` still
  work.
- If you installed the `standby-lx` plugin, uninstall it
  (`claude plugin uninstall standby-lx@standby-lx`) and install
  `eos-programmer`. Venue files in `~/.eos-mcp/` are unaffected.

## 0.1.0 — 2026-12-21

First tagged release. It shipped under the interim name Standby LX; the
project was called eos-mcp before that and is Eos Programmer from 0.1.1.

### What is in it

- An MCP server that speaks OSC over TCP to ETC Eos-family consoles (Ion Xe,
  Element, Gio, ETCnomad), with 51 tools: connect and probe, load the show,
  resolve areas and fixture capabilities, set channels and color, build
  scenes, record and edit sandbox cues, effects, presets, palettes, subs and
  macros, patch editing, a "why is this light on?" diagnostic, and rig-change
  detection between sessions.
- Four skills: **eos-onboard** (one-time theater setup by conversation),
  **eos-control** (everyday look building), **eos-effects**, and
  **eos-syntax**.
- The safety boundary: AI-built cues go to sandbox cue list 99, and reach a
  show list only through an explicit promote. Nothing is recorded unless the
  user asks.
- Per-venue files (area map, venue frame, house rules) that live in
  `~/.eos-mcp/`, outside the software, and survive updates.

### New in this release

- **One-command install.** The repository is now a Claude Code plugin and its
  own plugin marketplace. `scripts/install.sh` and `scripts/install.ps1`
  install uv if needed and then the plugin; with uv already present,
  one `/plugin install` command is enough (see the README for the current
  command).
  No clone, no virtual environment, no separate skill install.
- **Plugin settings** for the console's IP address and OSC TCP port.
- **Renamed** away from eos-mcp, with new console commands (superseded by
  the 0.1.1 names above).
- An empty `EOS_MCP_*` setting now means "use the default" instead of a
  startup error.
- Community files: code of conduct, security policy, issue forms for bug
  reports, venue reports and probe runs, and a guide for testing at a new
  venue ([docs/test-at-your-venue.md](docs/test-at-your-venue.md)).

### Kept for compatibility

- The `eos-mcp-stdio` and `eos-mcp-http` commands still work.
- Settings keep the `EOS_MCP_` prefix and venue files stay in `~/.eos-mcp/`.
- The Python package is still imported as `eos_mcp`.
- The skill folder moved from `skill/` to `skills/` (where the plugin loader
  looks); `scripts/install_skill.*` follow it.

### Tested on

- ETCnomad (Eos 3.3.8) on Windows: the full suite and the manual tests.
- One real console in an in-the-round venue: the skill-driven session and the
  safety boundary. The automated acceptance harness has run on Nomad only.

### Not in this release

- Connecting from an API-based Claude (an agent or app on the Claude API,
  without Claude Code). Planned for a later release.
- Remote or phone access. The HTTP + OAuth transport is built but parked.
- A proscenium or thrust venue has not yet been tested on real hardware.
- Not yet on PyPI or in the official MCP Registry. `server.json` and the
  `Publish` workflow are ready; they need the owner's PyPI account set up as
  a trusted publisher first.

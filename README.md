<p align="center">
  <img src="https://raw.githubusercontent.com/hufcat05/eos-programmer/main/assets/icon.png" alt="Eos Programmer icon: a friendly robot standing in three colored stage-light beams under a lighting truss" width="160">
</p>

# Eos Programmer

Natural-language programming for ETC Eos lighting consoles (Ion Xe, Element, Gio, Nomad): a Python MCP server and a set of Claude skills, installed as one Claude Code plugin.

In lighting, the *programmer* is the person at the console who turns what the designer asks for into keystrokes. Eos Programmer does that job from plain language, for the many venues that have a console and nobody to program it. Like a good programmer, it does not put anything in your show on its own: what it builds waits in a sandbox cue list and reaches your show only when you say so.

**Programming-mode only.** This system is designed for offline programming sessions and previewing. It is not for live show playback.

> Formerly **eos-mcp**, and for one day (the v0.1.0 release) **Standby LX**; the old GitHub addresses redirect here. The `eos-mcp-stdio` command, the `EOS_MCP_*` settings and the `~/.eos-mcp/` venue folder keep their names, so an existing setup keeps working.

## Install (one command)

You need [Claude Code](https://claude.com/claude-code) installed and signed in, on a laptop that is on the same network as the console.

**macOS / Linux**

```bash
curl -fsSL https://raw.githubusercontent.com/hufcat05/eos-programmer/main/scripts/install.sh | sh
```

**Windows (PowerShell)**

```pwsh
irm https://raw.githubusercontent.com/hufcat05/eos-programmer/main/scripts/install.ps1 | iex
```

The installer adds [uv](https://docs.astral.sh/uv/) if you do not have it (it runs the server and fetches the right Python for you), then installs the plugin. Read [`scripts/install.sh`](scripts/install.sh) or [`scripts/install.ps1`](scripts/install.ps1) first if you like; each is about forty lines.

Already have uv? Then it is one Claude Code command:

```
/plugin install eos-programmer --marketplace hufcat05/eos-programmer
```

Then start Claude Code and say **"help me set up my theater."** Full walk-through, console settings and troubleshooting: [docs/install.md](docs/install.md).

<!-- mcp-name: io.github.hufcat05/eos-programmer -->

### Look before you install

[![Eos Programmer MCP server](https://glama.ai/mcp/servers/hufcat05/eos-mcp/badges/score.svg)](https://glama.ai/mcp/servers/hufcat05/eos-mcp)

The [Glama listing](https://glama.ai/mcp/servers/hufcat05/eos-mcp) (still under the project's old name) lets you browse all of the server's tools and see its quality score without installing anything.

## Founding venues wanted

This has run on ETCnomad and on one real console, in one in-the-round theater. It needs more rooms. If you have an Eos-family console and an afternoon when the stage is dark, [docs/test-at-your-venue.md](docs/test-at-your-venue.md) says what to try and what to send back. Skeptical of AI near your rig? You can help without using it at all: run one of the probe scripts on your console and post what it printed.

Questions and ideas go in [Discussions](https://github.com/hufcat05/eos-programmer/discussions).

## What it does

- Speaks OSC to an Eos console over TCP (default port 9000, OSC 1.0 framing — see "OSC port" below).
- Builds a typed show model from live OSC, USITT ASCII export, and a user-authored YAML area map.
- Lets you give natural-language commands like *"create a warm sunset wash in DSC that fades over 3 minutes"* and writes the resulting cue into a **sandbox cue list** (default 99). You explicitly promote vetted cues to your main list.
- Builds and edits effects (chases, rainbows, color fades, movement) using Eos's built-in effect library (901–918) and custom effects over OSC.
- Runs as a local stdio MCP server: **Claude Code on a laptop on the same network as the console** is the supported setup. (An HTTP + OAuth transport for remote/phone access exists but is parked — see `docs/install.md`.)

### Coming later: an API-based Claude

Today the only supported way in is Claude Code. Connecting Eos Programmer to an API-based Claude (your own agent or app built on the Claude API, with no Claude Code in the loop) is planned for a later release and is **not in v0.1.0**. The server is a standard MCP server, so nothing in the design blocks it; what is missing is a supported, tested path and its documentation.

> **New to Eos?** See [`docs/eos-concepts.md`](docs/eos-concepts.md) for a developer-oriented primer on the domain (channels, cues, **tracking**, palettes, blind vs live, the sandbox model) — enough to work on this codebase without being a lighting designer.

> *Not built (deferred stretch goal):* drafting cues automatically from a scanned script. It's inherently director/theater-specific, so it's deliberately kept out of the generic core — see `docs/implementation-plan.md` → Stretch goals.

## Setting up YOUR theater (start here if you run a venue)

This repo ships **generic**; every theater is different, and the system is
built expecting you to teach it yours. You own a small set of per-venue
files in `~/.eos-mcp/` (never inside this repo) that survive every update
to this software:

- an **area map** naming your stage's areas in your venue's own
  vocabulary, referencing your console's groups, and declaring your
  room's spatial frame (proscenium / thrust / in-the-round, plan
  orientation) so directional language means the right thing in *your*
  space;
- **venue guidance** — your theater's **house rules** ("subs 1-3 are our
  house-light presets, never overwrite them"). **The skills prioritize
  your rules over their own built-in guidance whenever the two
  conflict.** You don't write this file by hand: tell the assistant
  "remember for this theater: …" and it saves the rule for every future
  session (a fresh setup is offered this the first time it connects).

1. **Install** with the one command above ([docs/install.md](docs/install.md)
   has the details and the console settings).
2. **Say "help me set up my theater."** The **eos-onboard** skill guides
   the whole one-time commissioning conversationally: it discovers what
   your console already knows, asks you questions in plain language
   (your groups, your room's shape, your house rules), builds the venue
   files from your answers, and then verifies its map by lighting each
   area while you watch. Nothing to pre-write, nothing to copy.
3. **[docs/venue-setup.md](docs/venue-setup.md)** — the same setup as a
   step-by-step reference, if you prefer doing it manually or want to
   understand what onboarding created.

## Skills

Four Claude skills ship in [`skills/`](skills/) and are installed by the
plugin (they appear as `eos-programmer:eos-control` and so on):

- **eos-control** — the natural-language workflow: connect, understand the rig
  (areas + fixture capabilities), build/preview looks and scenes, and promote
  approved cues. This is the one that turns *"warm sunset in E3"* into a cue.
- **eos-effects** — the effects library reference (chases, rainbows, color
  fades, movement, ramps) so *"rainbow chase on the strips"* picks the right
  built-in effect and fixtures.
- **eos-syntax** — an Eos command-line / OSC syntax reference for raw commands
  and verifying behavior.
- **eos-onboard** — the one-time theater commissioning: *"help me set up my
  theater"* walks a venue owner from a fresh install to a complete local
  venue kit (areas + geometry, venue frame, tags/contexts, house rules),
  verified by lighting each area with the owner watching.

## Install & run against a real console

See **[docs/install.md](docs/install.md)** for the live-theater setup (Claude
Code + Eos Programmer on one laptop on the console's network). The Quick start below
is for local development on Windows + Nomad, working from a clone of this repo
instead of the installed plugin.

## Status

The core is complete and signed off on Nomad and on one real console (an
in-the-round venue): connect → show → areas/geometry → capabilities → live
control → sandbox cues → scenes, effects, presets, cue timing/attributes,
the tracking diagnostic, rig-change detection, and the one-time theater
onboarding. See [PROGRESS.md](PROGRESS.md) for phase status and what is
still open before a second venue.

## Quick start (development, Windows + ETC Nomad)

**Prerequisites:** Python 3.12, [Claude Code](https://claude.com/claude-code),
and **ETC Nomad** — a free download from [etcconnect.com](https://www.etcconnect.com/Products/Consoles/Eos-Family/ETCnomad/Features.aspx).
Nomad runs the real Eos software offline (output is capped without a dongle,
which is fine for programming/testing); it's your disposable virtual theater.

1. Install Python 3.12 and launch Nomad with a blank or test show.
2. From this directory:
   ```pwsh
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -e ".[dev,http]"
   ```
3. Launch ETC Nomad and enable **BOTH OSC RX and OSC TX** under
   Settings → System Settings → Show Control → OSC. Set **OSC RX TCP Port = 9000**
   and leave **Use TCP SLIP** unchecked. OSC TX must be on even on TCP — Eos
   gates all `/eos/out/...` replies behind the TX toggle regardless of transport.
   See "OSC port" below for why we use 9000 instead of the documented default 3032.

   Then **import the bundled test rig** so the auto-loaded area map and the demo
   commands have movers/LEDs to target — a blank Nomad show has no patch, so
   "warm sunset in E3" would otherwise land on nothing. In Nomad: Browser →
   **File → Import → USITT ASCII** → select **`config/test_theater.asc`** →
   choose **Custom fixtures**. Re-enable OSC RX/TX afterward (importing a show
   resets them). The bundled `config/area_map.example.yaml`, which the server
   auto-loads, is tuned to this rig.
4. Run the stdio server:
   ```pwsh
   eos-programmer
   ```
5. Or run the tests:
   ```pwsh
   pytest
   ```

## Developing this project (collaborators)

This repo is set up so another developer (or another Claude Code instance) can
clone it and pick up the work with the same context and discipline.

### Run the MCP and the skill together, locally

1. **Install + run the MCP** as in the Quick start above (`eos-programmer`), with
   ETC Nomad providing a virtual console on `127.0.0.1:9000`.
2. **Register the MCP with Claude Code** so the skill can call its tools:
   ```pwsh
   claude mcp add eos-programmer -- eos-programmer
   ```
   (or point at the venv entry point directly; `eos-mcp-stdio` is the same
   command under its old name). Confirm with `claude mcp list`. If you also
   have the plugin installed, disable one of the two so the tools are not
   registered twice.
3. **The skills load automatically:**
   - The **development skill** (`.claude/skills/eos-mcp-dev/`) auto-loads
     whenever you run Claude Code *inside this repo* — it carries the
     architecture, the phased-TDD + pull-request workflow, the test-environment
     automation rules, and the "never assume over OSC" discipline. Read it (or
     just let it load) before changing code.
   - The **product skills** (`skills/eos-control`, `skills/eos-effects`,
     `skills/eos-syntax`) are what an end user installs to *operate a console*.
     To exercise them while developing, install with
     `scripts/install_skill.ps1` (Windows) / `scripts/install_skill.sh`
     (macOS/Linux), which copies them to `~/.claude/skills/`.
4. **Drive it.** With Nomad up and the MCP registered, ask Claude things like
   *"connect to the console, then build a warm sunset in E3"* — the skill calls
   the MCP, which drives Nomad over OSC. Use the `scripts/setup_phase*.py`
   helpers to put Nomad into a known state first.

### Where the project knowledge lives

- **`PROGRESS.md`** — single source of truth for phase status and the commit
  log. Read it first, every session.
- **`docs/implementation-plan.md`** — the full architecture, locked decisions,
  repo layout, MCP surface, and per-phase test requirements.
- **`docs/eos-osc-findings.md`** — console-verified facts about what the Eos OSC
  interface can and can't do. Read before investigating any OSC behavior;
  append to it when you verify something new.
- **`docs/eos-concepts.md`** — a domain primer (channels, cues, tracking,
  palettes, blind vs live, the sandbox model) for developers who aren't
  lighting designers.
- **`.claude/skills/eos-mcp-dev/SKILL.md`** — the development workflow and the
  non-negotiable rules, in one place.

### Contribution workflow — pull requests only

**Do not commit or push directly to `main`.** Every change goes in by PR:

```pwsh
git checkout -b feat/your-change      # branch off main
# ...make the change with its tests...
pytest; ruff check .
git add <your files>; git commit -F <message-file>
git push -u origin feat/your-change
gh pr create --fill                   # open the PR for human review
```

Keep commits granular and conventional (`feat:`, `fix:`, `test:`, `docs:`,
`chore:`). Each phase ships only with unit + functional + manual tests and a
`PROGRESS.md` update (see the dev skill for the full quality gate).

## OSC port

Two ports are common. A **real venue console** typically answers OSC on
**TCP 3032** (the one real board this project has run on did). On a
**Nomad PC install**, Eos's native console-control protocol often holds
3032, so OSC TCP can't reuse it — the project's development default is a
custom **port 9000** with OSC 1.0 (packet-length) framing. ETC's other
escape hatch is **port 3037 + SLIP framing (OSC 1.1)** ("Use TCP SLIP").

Read the port off the console (Setup → System Settings → Show Control →
OSC) and pass it: `connect_console` accepts `port=` and `mode=` per
session, and `EOS_MCP_CONSOLE_PORT` / `EOS_MCP_OSC_MODE` change the
defaults.

## Repo layout

See the implementation plan in [`docs/`](docs/) and [PROGRESS.md](PROGRESS.md).

## License

MIT — see [LICENSE](LICENSE).

Eos Programmer is an independent open-source project. It is not affiliated with,
endorsed by, or supported by ETC (Electronic Theatre Controls, Inc.). "Eos",
"Ion", "Gio", "Element", and "ETCnomad" are trademarks of ETC and are used
here only to identify the consoles this software talks to.

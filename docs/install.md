# Install & run (live theater)

How to get Eos Programmer driving a real Eos console (Ion Xe / Gio / Element)
from Claude Code. **The supported setup is one laptop**: Claude Code and
Eos Programmer run on a laptop that is on the same network as the console.
Claude Code launches the server over stdio; the server reaches the board
over OSC by its IP. Nothing is exposed, no tunnel, no open ports.

```
 laptop: Claude Code ──stdio──> eos-programmer ──OSC/TCP──> Eos console
                      (same network as the console)
```

Claude Code itself needs the internet. Most lighting networks don't have it,
so the usual arrangement is a wired connection to the lighting network plus
Wi-Fi for the internet. That works as-is; just don't bridge the two.

Do a **dry run on Nomad first** (point at `127.0.0.1`) to shake out install
issues before touching the real board. A blank Nomad show has no patch — import
`config/test_theater.asc` (Browser → File → Import → USITT ASCII → **Custom
fixtures**) to give it movers/LEDs to drive, then re-enable OSC RX/TX. (On the
real board you use your own rig and the venue files onboarding creates.)

---

## 1. Prerequisites

- Claude Code installed (`claude` CLI) and signed in.
- The console reachable on the network (know its IP — see step 3).

You do **not** need to install Python or git. The installer adds
[uv](https://docs.astral.sh/uv/), which fetches the right Python the first
time the server starts.

## 2. Install (one command)

**macOS / Linux**

```bash
curl -fsSL https://raw.githubusercontent.com/hufcat05/eos-programmer/main/scripts/install.sh | sh
```

**Windows (PowerShell)**

```pwsh
irm https://raw.githubusercontent.com/hufcat05/eos-programmer/main/scripts/install.ps1 | iex
```

This installs uv if it is missing, adds this repository as a Claude Code
plugin marketplace, and installs the **eos-programmer** plugin: the MCP server
and the four skills together. If you already have uv, the same thing from
inside Claude Code is:

```
/plugin install eos-programmer --marketplace hufcat05/eos-programmer
```

The first time Claude Code starts the server, uv downloads Python and the
server's dependencies. That takes a minute or so and needs the internet; if
the tools are not there on the very first launch, wait and restart Claude
Code once.

**To update later:** `claude plugin marketplace update eos-programmer`, then
`claude plugin update eos-programmer@eos-programmer`, then restart Claude Code. Your
venue files live in `~/.eos-mcp/`, outside the plugin, and survive updates.

## 3. Enable OSC on the console & find its IP

On the Eos console (or Nomad): **Setup → System Settings → Show Control →
OSC**:

- **OSC RX**: on, **TCP**, **"Use TCP SLIP" unchecked** (OSC 1.0 framing).
- **OSC TX**: on. Eos gates every `/eos/out/...` reply behind TX, even on TCP.
- **Note the OSC TCP port** shown there. Two values are common:
  - **3032** — what a real venue console typically has (the one real board
    this project has run on answered here). Use it as-is.
  - **9000** — the project's Nomad default. On Nomad, set the RX TCP port to
    9000 (Eos's native console protocol often holds 3032 on a PC install).
  Either works; you just have to tell `connect_console` which one (step 6).
  A desk quoting "OSC port 8000" is showing the **UDP** port — not our link.

The board's IP: **Setup → System → Network** (or `About`). On Nomad it's the
PC's IP; for a local dry run use `127.0.0.1`.

> **Loading or importing a show can silently turn OSC TX off** — Show Control
> settings ride in the show file. If TCP connects but nothing replies, re-check
> RX/TX here before suspecting anything else.

## 4. The skills

Nothing to do: the plugin installed them. Four skills ship with it:
**eos-onboard** (one-time theater setup), **eos-control** (the everyday
natural-language workflow), **eos-effects** (the chases/rainbows/movement
reference), and **eos-syntax** (an Eos command-line reference). In Claude
Code they are listed as `eos-programmer:eos-onboard` and so on; you do not need
to type those names, just say what you want.

## 5. Tell it where the console is (optional)

You can simply say the address in conversation ("connect to the console at
10.101.1.50 port 3032"). To save it so you never have to, set the plugin's
two options, **Console IP address** and **Console OSC TCP port**: run
`/plugin` in Claude Code, choose eos-programmer, and configure it. From a
terminal the same thing is:

```bash
claude plugin install eos-programmer@eos-programmer --config console_host=10.101.1.50 --config console_port=3032
```

Left alone, the defaults are `127.0.0.1` and `9000` (ETCnomad on the same
computer, set up as in step 3).

### Installing from a clone instead (developers)

If you are changing the code, work from a clone and register that copy
directly instead of using the plugin:

```bash
git clone https://github.com/hufcat05/eos-programmer.git
cd eos-programmer
uv venv && uv pip install -e ".[dev,http]"
claude mcp add eos-programmer --scope user -- /ABS/PATH/eos-programmer/.venv/bin/eos-programmer
./scripts/install_skill.sh            # copies the skills to ~/.claude/skills/
```

(On Windows the script is `.venv\Scripts\eos-programmer.exe` and the skill
installer is `scripts\install_skill.ps1`.) `EOS_MCP_CONSOLE_HOST` and
`EOS_MCP_CONSOLE_PORT` set the defaults in this mode; see
`config/server.env.example`.

## 6. First run

**Setting up a NEW theater?** Start a Claude Code session and say
**"help me set up my theater"**. The **eos-onboard** skill runs the one-time
commissioning conversationally (connect → discovery → areas/geometry → the
room's frame → house rules → verified by lighting each area while you watch)
and creates the venue files under `~/.eos-mcp/`. Tell it the board's IP and
OSC port if you didn't set the defaults above.

The sequence below is the everyday-session smoke check once a venue is set
up. Start a Claude Code session and say:

1. **"Connect to the console at `<board-ip>` port `<port>` and ping it."**
   → `connect_console` returns connected.
2. **"Load the show and tell me what areas and fixtures you see."**
   → `load_show` + `list_areas` + `list_capabilities`. **Confirm it lists
   your real fixtures** (movers, LEDs, dimmers) before going further.
3. **"Which fixtures in `<an area>` can do color?"** → `fixtures_with`.
4. **"Make a warm wash in `<area>` at 70% in the sandbox."**
   → `create_scene_in_sandbox` → records to list 99 only.
5. **"Fire the sandbox cue so I can see it."** → `fire_sandbox_cue`.
6. **"Show me the sandbox cues."** → `list_sandbox_cues`.
7. Only when you're happy: **"Promote it to main list 1 cue 90."**
   → `promote_sandbox_cues`. This is the first thing that touches the show.

To clean up a test: `clear_sandbox confirm true`, and delete any promoted
test cues with `raw_command "Delete Cue 1 / 90 # #"`.

## Safety recap

- AI cues live in sandbox list **99**; only `promote_sandbox_cues` reaches the
  show. Verify list 1 is untouched until you promote.
- Consider testing into an **empty/dark cue list** on the real board first.
- Offline programming only — never during a show.

## Troubleshooting

- **Connect times out / refused:** wrong IP, wrong port (try the other of
  3032 / 9000), or a firewall between the laptop and the board. The laptop
  must be on the console's network.
- **TCP connects but ping never replies:** OSC TX is off (show loads turn it
  off), or SLIP is checked when it shouldn't be. Fix at the desk, step 3.
- **Connected but `load_show` finds nothing:** wrong board IP, or the console
  has no patch.
- **No Eos Programmer tools at all:** run `/mcp` in Claude Code and look at the
  eos-programmer server. On the very first launch uv may still be downloading
  Python; wait a minute and restart Claude Code. If it says `uv` was not
  found, open a new terminal (so the PATH change from the installer applies)
  and start Claude Code from there.
- **Skill didn't load:** run `/plugin` and check eos-programmer is installed and
  enabled; restart Claude Code.
- **A new tool is "missing":** a long-lived stdio MCP keeps its startup tool
  set — fully exit and relaunch Claude Code after updating the plugin.
- **Colors look wrong / missing:** confirm the fixture is color-capable
  (`fixtures_with`); dimmers can't take color by design.

## Other transports (parked)

A Streamable HTTP + OAuth transport (`eos-programmer-http`, also available under
its old name `eos-mcp-http`) and a Cloudflare Tunnel guide exist for remote
or phone access (`docs/cloudflare-tunnel.md`). They are built and
smoke-tested but **not the supported path** — the project assumes Claude
Code on a laptop beside the console.

## Coming later: an API-based Claude

Connecting Eos Programmer to an API-based Claude (your own agent or app on the
Claude API, without Claude Code) is planned for a later release. It is not
part of v0.1.0 and there is no supported way to do it yet.

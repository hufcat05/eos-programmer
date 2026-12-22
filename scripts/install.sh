#!/bin/sh
# Eos Programmer one-command installer (macOS / Linux).
#
#   curl -fsSL https://raw.githubusercontent.com/hufcat05/eos-programmer/main/scripts/install.sh | sh
#
# What it does, in order:
#   1. Checks that Claude Code (the `claude` command) is installed.
#   2. Installs `uv` (the Python launcher the plugin uses to run its server)
#      if it is not already present, using uv's official installer.
#   3. Adds this repository as a Claude Code plugin marketplace.
#   4. Installs the eos-programmer plugin (the MCP server and the four skills).
#
# It does not touch a lighting console and it writes no venue files.
set -eu

REPO="hufcat05/eos-programmer"
PLUGIN="eos-programmer"

say() { printf '%s\n' "$*"; }
fail() { printf 'eos-programmer install: %s\n' "$*" >&2; exit 1; }

command -v claude >/dev/null 2>&1 || fail "Claude Code is not installed (no 'claude' command found). Install it from https://claude.com/claude-code, sign in, then run this again."

if ! command -v uv >/dev/null 2>&1; then
    say "Installing uv (runs the Eos Programmer server; one-time)..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    # The uv installer puts the binary here; make it visible to the rest of
    # this script without requiring a new shell.
    PATH="${HOME}/.local/bin:${HOME}/.cargo/bin:${PATH}"
    export PATH
    command -v uv >/dev/null 2>&1 || fail "uv was installed but is not on PATH yet. Open a new terminal and run this again."
fi

say "Adding the Eos Programmer plugin marketplace..."
claude plugin marketplace add "${REPO}" || say "(marketplace already added, continuing)"

say "Installing the Eos Programmer plugin..."
claude plugin install "${PLUGIN}@${PLUGIN}"

say ""
say "Done. Next:"
say "  1. On the console: Setup > System Settings > Show Control > OSC."
say "     Turn on OSC RX and OSC TX (TCP, 'Use TCP SLIP' unchecked) and note the TCP port."
say "  2. Start Claude Code (run: claude) and say:  help me set up my theater"
say ""
say "Offline programming only. Never during a live show."

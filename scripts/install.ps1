<#
.SYNOPSIS
    Eos Programmer one-command installer (Windows).
.DESCRIPTION
    irm https://raw.githubusercontent.com/hufcat05/eos-programmer/main/scripts/install.ps1 | iex

    What it does, in order:
      1. Checks that Claude Code (the `claude` command) is installed.
      2. Installs `uv` (the Python launcher the plugin uses to run its server)
         if it is not already present, using uv's official installer.
      3. Adds this repository as a Claude Code plugin marketplace.
      4. Installs the eos-programmer plugin (the MCP server and the four skills).

    It does not touch a lighting console and it writes no venue files.
#>
$ErrorActionPreference = "Stop"

$Repo = "hufcat05/eos-programmer"
$Plugin = "eos-programmer"

if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
    throw "Claude Code is not installed (no 'claude' command found). Install it from https://claude.com/claude-code, sign in, then run this again."
}

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "Installing uv (runs the Eos Programmer server; one-time)..."
    Invoke-RestMethod https://astral.sh/uv/install.ps1 | Invoke-Expression
    # The uv installer puts the binary here; make it visible to the rest of
    # this script without requiring a new terminal.
    $env:Path = "$env:USERPROFILE\.local\bin;$env:Path"
    if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
        throw "uv was installed but is not on PATH yet. Open a new terminal and run this again."
    }
}

Write-Host "Adding the Eos Programmer plugin marketplace..."
claude plugin marketplace add $Repo
if ($LASTEXITCODE -ne 0) { Write-Host "(marketplace already added, continuing)" }

Write-Host "Installing the Eos Programmer plugin..."
claude plugin install "$Plugin@$Plugin"
if ($LASTEXITCODE -ne 0) { throw "Plugin install failed. See the message above." }

Write-Host ""
Write-Host "Done. Next:"
Write-Host "  1. On the console: Setup > System Settings > Show Control > OSC."
Write-Host "     Turn on OSC RX and OSC TX (TCP, 'Use TCP SLIP' unchecked) and note the TCP port."
Write-Host "  2. Start Claude Code (run: claude) and say:  help me set up my theater"
Write-Host ""
Write-Host "Offline programming only. Never during a live show."

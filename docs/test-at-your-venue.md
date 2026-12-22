# Test Eos Programmer at your venue

Eos Programmer has run on ETCnomad and on one real console, in one in-the-round
theater. Every room is different, and the only way to find out what breaks in
yours is for someone to try it there. This page is for that person.

You do not need to be a programmer. You do not need to name your venue.

## Is this safe to try on my console?

Read this part before deciding.

- **Offline only.** Never during a show, a rehearsal with actors under light,
  or any time someone else is relying on the rig.
- **Save your show file first**, under a new name, before you start. That is
  your undo for everything.
- **What it builds goes in cue list 99**, a sandbox list. Your real cue lists
  change only when you ask for a specific cue to be promoted into them.
- **It never records a cue on its own.** Changing a light is live and
  temporary; storing it is a separate step you ask for.
- **It does move real lights.** When you ask for a look, the rig changes on
  stage, live. That is the point, and it is why the stage should be clear.
- **It works on its own console user** (user 2 by default), so it stays off
  the command line of whoever is at the desk.
- **It is new software.** It has been tested hard on a virtual console and
  used for real in one room. Things will be wrong in yours; finding them is
  the job.

If you would rather not let an AI near the rig at all, skip to
[Help without the AI](#help-without-the-ai).

## What you need

- An Eos-family console (Ion Xe, Element, Gio, or ETCnomad with your show
  file).
- A laptop on the console's network, with [Claude Code](https://claude.com/claude-code)
  installed and signed in. Claude Code needs the internet, so most people use
  a cable to the lighting network and Wi-Fi for the internet.
- One to two hours with the stage dark and nobody waiting on you.

No console free? ETCnomad is a free download and runs the real Eos software.
A report from Nomad with your own show file loaded is still useful.

## The session

1. **Install** with the one command in [install.md](install.md), and turn on
   OSC RX and TX on the console as that page describes.
2. **Say "help me set up my theater."** Answer its questions in your own
   words. It will ask about your groups, the shape of your room, and your
   house rules, then light each area in turn and ask you whether it got the
   right lights. Tell it when it is wrong.
3. **Ask for a few looks the way you would ask a person**, for example:
   - "give me a warm wash across the whole stage at about seventy percent"
   - "make stage left cooler than stage right"
   - "which of my lights can change color?"
   - "why is that light on?" (point it at a channel that is up)
4. **Save one look and look at where it went.** Ask it to save a look as a
   cue, then check on the console that it landed in list 99 and that your
   main list is untouched.
5. **Promote one cue, if you are comfortable.** Ask it to copy a sandbox cue
   into an empty cue number in a scratch list, and check the result on the
   console. Skip this step if you would rather not; say so in your report.
6. **Clean up.** Ask it to clear the sandbox. If in doubt, reload the show
   file you saved at the start.

## What to send back

Open a **[venue report](https://github.com/hufcat05/eos-programmer/issues/new?template=venue_report.yml)**.
The form asks for the room's shape, the console and software version, a rough
idea of the rig, where you got stuck, and what it got wrong. Short and blunt
is fine.

The most valuable things to report:

- The first place you had to stop and work something out.
- Any time what it **said** it did and what the lights **did** were not the
  same.
- Anything it got wrong about left, right, upstage, downstage, or which
  lights cover which area.
- A fixture type it did not understand.
- Anything at all that changed in your real cue lists without you asking.
  Report that one even if you are not sure.

**Leave out** IP addresses, Wi-Fi names, and show files or paperwork that are
not yours to share. Your venue's files stay on your laptop in `~/.eos-mcp/`;
nothing is uploaded to this project.

## Help without the AI

What a console really answers over OSC differs between models and software
versions, and this project's knowledge of it comes from one console and
Nomad. You can widen that without involving an AI at all.

The `scripts/probe_*.py` files each send a fixed set of OSC messages and
print the replies. **Read a probe before running it**: most only ask
questions, but some set levels or record into a scratch area to see what the
console reports, and the script's opening comment says which. Run them
offline, on a saved show. Running them needs the developer install (a clone
of this repository; see "Installing from a clone" in [install.md](install.md)),
for example `python -m scripts.probe_show_name`.

Post the output as a **[probe run](https://github.com/hufcat05/eos-programmer/issues/new?template=probe_run.yml)**.
If your console disagrees with [eos-osc-findings.md](eos-osc-findings.md),
that is exactly what we want to hear.

## Becoming a founding venue

A founding venue is simply one that tried it early and told us the truth. If
you are willing to be listed in the release notes (by venue name, by your own
name, or anonymously as "a 200-seat proscenium house"), say so in your
report. If you want to go further, one venue contributing one fix, one
fixture quirk, or one probe result as a pull request is how this project is
meant to grow; [CONTRIBUTING.md](../CONTRIBUTING.md) explains how.

Questions before you start: ask in
[Discussions](https://github.com/hufcat05/eos-programmer/discussions).

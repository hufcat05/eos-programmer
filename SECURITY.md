# Security

Eos Programmer sends commands to real lighting hardware, so a security or safety
problem here can mean lights doing something nobody asked for.

## Report privately

Please do **not** open a public issue for a vulnerability. Use GitHub's
private reporting instead: on this repository, go to **Security → Report a
vulnerability**. You will get a reply there.

Things worth reporting this way:

- Any path that writes to a show's cue lists without an explicit
  `promote_sandbox_cues` (the sandbox boundary is the core safety promise).
- Any way a cue gets recorded without the user asking for it.
- Problems in the parked HTTP/OAuth transport (`eos-mcp-http`): token
  handling, the approval page, anything reachable from the network.
- Anything that leaks venue files from `~/.eos-mcp/`.

## Supported versions

The project is pre-1.0. Fixes land on `main` and in the next tagged release;
older tags are not patched.

## Scope notes

The supported deployment is a laptop on the console's own network, speaking
OSC to the console and stdio to Claude Code. Nothing listens on the network in
that setup. The HTTP transport is built but parked, and is not recommended for
use on a production network.

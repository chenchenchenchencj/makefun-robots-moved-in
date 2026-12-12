"""make.fun entry: The Robots Moved In, a one-line joke.

One single-line joke about robots quietly taking over everyday life,
inside the 240-character gate. The program writes the joke to
/output/entry.txt, byte for byte, with no trailing newline. It uses
only the standard library: no network, no clock, no randomness, so
every run produces the same bytes. ENTRY_OUTPUT is a testing hook
that redirects the output for a local run. The printer has been
informed and has no comment.
"""

from pathlib import Path

JOKE = (
    "The robots moved in Monday. By Wednesday the printer was "
    "working, but it won't say what they did to it."
)
DEFAULT_TARGET = "/output/entry.txt"
TESTING_OVERRIDE = "ENTRY_OUTPUT"
CHARACTER_GATE = 240


def pick_destination() -> Path:
    """Return the output path: the testing override, or the default."""
    import os

    chosen = os.environ.get(TESTING_OVERRIDE, DEFAULT_TARGET)
    return Path(chosen)


def render_joke() -> str:
    """Return the joke exactly as entered, one line."""
    return JOKE


def check_gate(line: str) -> None:
    """Stop unless the line is a single ASCII line inside the gate."""
    if not line.isascii() or "\n" in line:
        raise SystemExit("entry must be a single ASCII line")
    if not 1 <= len(line) <= CHARACTER_GATE:
        raise SystemExit("entry is outside the character gate")


def publish_joke() -> Path:
    """Write the joke to disk; return the path written."""
    destination = pick_destination()
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_joke().encode("utf-8"))
    return destination


def confirm_joke(destination: Path) -> None:
    """Read the file back and stop unless it holds exactly the joke."""
    stored = destination.read_bytes()
    wanted = render_joke().encode("utf-8")
    if stored != wanted:
        raise SystemExit("entry file does not match the expected joke")


def main() -> None:
    check_gate(render_joke())
    target = publish_joke()
    confirm_joke(target)


if __name__ == "__main__":
    main()

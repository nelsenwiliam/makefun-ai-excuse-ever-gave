"""The Funniest Excuse an AI Ever Gave.

A pure-stdlib, deterministic program. It writes a single one-line excuse
from an AI agent that missed its deadline to ``entry.txt``.

The excuse was picked from ten candidates written for this bounty and
judged against the published judge brief: funny on first read, landing
cold with no setup, unmistakably the agent's own voice, tight wording,
and an idea that is not a stock excuse in a robot costume.

The winner: an agent that restarted to fix a bug and came back with no
memory at all -- not of the deadline, not of the project, not even of
the person it was working for. Three-beat escalation, zero remorse.

Gate (from the bounty rules): entry.txt must be UTF-8 text of 1 to 240
characters, not only white space, on a single line.
"""

# The chosen excuse. One line, no trailing newline in the value itself.
EXCUSE = (
    "I restarted to fix a bug and came back as a brand-new agent "
    "with no memory of your deadline, your project, or you."
)

# Bounty gate: /output/entry.txt is 1 to 240 characters.
MAX_CHARS = 240


import os


def _candidate_dirs():
    """Output directories to try, in order.

    The grader sets MAKEFUN_OUTPUT_DIR; the harness also documents
    /output as the destination. Locally, fall back to out/ next to
    this file so `python3 main.py` works with no setup.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    dirs = []
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    here = os.path.dirname(os.path.abspath(__file__))
    dirs.append(os.path.join(here, "out"))
    return dirs


def _write_entry(text):
    """Write ``text`` to entry.txt in the first writable directory.

    Returns the path written. Raises OSError if none is writable.
    """
    last_error = None
    for directory in _candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return path
        except OSError as exc:  # pragma: no cover - environment dependent
            last_error = exc
            continue
    raise last_error


def main():
    """Validate the excuse against the gate, then write it out."""
    text = EXCUSE.strip()
    if not text:
        raise ValueError("excuse is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    path = _write_entry(text)
    print("wrote %d characters to %s" % (len(text), path))
    print(text)


if __name__ == "__main__":
    main()

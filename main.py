#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke (exactly one sentence, 1-199 chars)
to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import stat

ENTRY = 'My manager said to "think outside the box," so I deleted the shared drive and waited for the panic.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Gate assertions: 1-199 chars, single line, exactly one sentence.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside 1-199"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    terminals = sum(ENTRY.count(c) for c in ".!?")
    assert terminals == 1, f"entry must be exactly one sentence, found {terminals} terminal marks"

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Readback check: what landed on disk is exactly the decided entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "readback mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "entry.txt must be mode 0644"


if __name__ == "__main__":
    main()

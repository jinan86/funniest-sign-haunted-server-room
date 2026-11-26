#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one funny sign line to /output/entry.txt.

The sign: a warning taped to the haunted server room door. Rack 7 is the
legacy box nobody dares to touch, and the ghost living inside it is measured
the way sysadmins measure everything: by uptime. 100% since 1998.
"""

import os

ENTRY = "Do not reboot Rack 7. The ghost inside has had 100% uptime since 1998."


def main() -> None:
    # The gate allows 1 to 120 characters; fail loudly instead of
    # writing an entry the judge would never see.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-120")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

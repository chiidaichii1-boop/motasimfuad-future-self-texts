"""Texts From Your Future Self.

Writes one funny text message from the writer's future self to
``entry.txt`` inside the output directory given by the
``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``).

Standard library only. Deterministic: the same line every run.
The text is well under the competition's 200-character gate.
"""

import os

TEXT = (
    "hey, it's you from 2038. you finally fix the squeaky door at 41, "
    "then miss the squeak so much you make it your ringtone. "
    "oil it now. future you is weird."
)


def main() -> None:
    # Never delete the output dir itself; only create it and write inside.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

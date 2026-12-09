"""Wi-Fi Password Punchline Sprint entry.

Writes one original one-line joke about Wi-Fi passwords to
``entry.txt`` inside the output directory. The output directory is
taken from the ``MAKEFUN_OUTPUT_DIR`` environment variable when the
grader sets it (the mount's stand-in outside the sandbox), and falls
back to ``/output`` inside the sandbox.

The text is a fixed constant: no randomness, no clock, no network and
no environment-derived content, so two runs produce byte-identical
output. The file holds exactly the joke text: one line, no trailing
newline, no leading or trailing spaces.
"""

import os

TEXT = "I change the Wi-Fi password when guests overstay: the politest eviction notice ever written."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Binary write: the exact bytes of the text, with no newline
    # translation and no trailing newline on any platform.
    with open(path, "wb") as f:
        f.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()

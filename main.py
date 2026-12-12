"""One-line Yelp review, spoken by a single pack of instant noodles.

The program writes exactly one line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
The line stays under the 199-character gate and never changes, so
every graded run produces byte-identical output.
"""

import os

REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 Third night this week, 2:17 a.m.: "
    "his bed's still waiting while he whispers over me and an essay due "
    "at nine\u2014I'm not dinner, I'm the other woman, and I'm mostly salt."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

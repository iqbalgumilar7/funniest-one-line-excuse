"""Write one meeting excuse using only the Python standard library."""

import argparse
from pathlib import Path


ENTRY = (
    "Sorry, I was testing our emergency procedure. "
    "Good news: saying my name louder works."
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("/output"),
        help="Output directory; defaults to /output for the competition sandbox.",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

from __future__ import annotations

import argparse
import sys

from bug_oracle.readings import Reading


def main() -> int:
    parser = argparse.ArgumentParser(
        description="A clairvoyant CLI that predicts bugs with dramatic flair.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Example: bug-oracle --target src/main.py",
    )
    parser.add_argument(
        "--target", "-t",
        default=None,
        help="What to read (file, module, or project name)",
    )
    parser.add_argument(
        "--quick", "-q",
        action="store_true",
        help="Skip the dramatic typing effect",
    )
    args = parser.parse_args()

    reading = Reading(target=args.target)
    if args.quick:
        import time
        orig = Reading._type_line
        Reading._type_line = lambda self, text: (print(text), None) or None

    reading.cast()
    return 0


if __name__ == "__main__":
    sys.exit(main())

from __future__ import annotations

import random
import time
from typing import Optional

from bug_oracle.omens import Omens


class Reading:
    def __init__(self, target: Optional[str] = None):
        self.target = target or "your codebase"

    def cast(self) -> None:
        print()
        self._type_line(f"The Bug Oracle gazes into {self.target}...")
        time.sleep(0.8)
        self._type_line("Consulting the celestial debugger...")
        time.sleep(0.6)
        self._type_line("The spirits of deprecated APIs stir...\n")
        time.sleep(0.5)

        self._reveal_omens()
        self._final_verdict()

    def _reveal_omens(self) -> None:
        omens = Omens.draw(3)
        for i, omen in enumerate(omens, 1):
            label = {0: "First", 1: "Second", 2: "Third"}[i - 1]
            serverity_symbol = {
                "minor": "~",
                "moderate": "!",
                "severe": "!!",
                "catastrophic": "!!!",
            }[omen["severity"]]

            print(f"  [{serverity_symbol}] The {label.lower()} omen:")
            self._type_line(f"      {omen['text']}")
            time.sleep(0.8)

    def _final_verdict(self) -> None:
        print()
        self._type_line("The Oracle has spoken.")
        time.sleep(0.3)

        good = Omens.good_omen()
        print(f"\n  Yet there is hope: {good}\n")

    @staticmethod
    def _type_line(text: str) -> None:
        import sys
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.015)
        sys.stdout.write("\n")
        sys.stdout.flush()

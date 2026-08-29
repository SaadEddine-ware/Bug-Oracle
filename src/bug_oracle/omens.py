from __future__ import annotations

import random

_BUG_OMENS = [
    "A stray semicolon haunts the void...",
    "The ghost of a null pointer rustles nearby...",
    "I see an off-by-one error in your future...",
    "A variable named `temp` shall betray you...",
    "The alignment of your brackets is cursed...",
    "An import cycle coils in the shadows...",
    "The spirits whisper of a hidden deadlock...",
    "A floating point waits for the wrong moment...",
    "The Oracle senses a magic number in the code...",
    "A function longer than 100 lines weeps silently...",
    "The tea leaves show a race condition at dawn...",
    "I glimpse a TODO that was never done...",
    "A deeply nested if shall bring thee grief...",
    "The runes speak of an unclosed file handle...",
    "A cached value grows stale under the moon...",
]

_GOOD_OMENS = [
    "The stars smile upon your test coverage...",
    "A lint-free path lies ahead...",
    "Your commit messages are pleasing to the gods...",
    "The CI pipeline glows with favorable light...",
    "A benevolent type system watches over you...",
]

_SEVERITY = ["minor", "moderate", "severe", "catastrophic"]


class Omens:
    @staticmethod
    def draw(num: int = 3) -> list[dict[str, str]]:
        results: list[dict[str, str]] = []
        items = random.sample(_BUG_OMENS, min(num, len(_BUG_OMENS)))
        for item in items:
            results.append({
                "text": item,
                "severity": random.choice(_SEVERITY),
            })
        return results

    @staticmethod
    def good_omen() -> str:
        return random.choice(_GOOD_OMENS)

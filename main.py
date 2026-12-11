"""Emit a single 3-ingredient recipe line to the grader's output folder.

The line names salmon, miso and butter, and the trick that lifts them —
browning the miso butter and basting the fish till it lacquers — is what
makes a three-ingredient home dish read as restaurant cooking.
"""

import os
from pathlib import Path

INGREDIENTS = ("salmon", "miso", "butter")
TRICK = "sear salmon in browned miso butter, baste till lacquered"
FINISH = "finish with the pan juices — rich, glossy, restaurant salmon."

RECIPE = f"{', '.join(INGREDIENTS).capitalize()}: {TRICK}, {FINISH}"


def resolve_output_dir():
    """Prefer the harness-provided directory over the fixed fallback."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return value
    return "/output"


def write_entry(folder):
    """Write the recipe line as the entry file, creating the folder first."""
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RECIPE, encoding="utf-8")


def run():
    """Entry point: resolve the folder, then write the single recipe line."""
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    run()

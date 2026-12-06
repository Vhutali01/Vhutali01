"""Builds both editions of the profile art into ../assets/halo and ../assets/skyrim.

    python tools/build_assets.py

Change the words in content.py. Halo artwork lives in halo.py, Skyrim in skyrim.py,
and shared helpers in common.py. All artwork is original and only *inspired by*
the two games: no official logos, fonts, screenshots or other game assets.
"""

from __future__ import annotations

import halo
import skyrim
from common import PUBLICATIONS


def main():
    print("Halo edition (dark mode)")
    halo.build()
    print("Skyrim edition (light mode)")
    skyrim.build()
    for p in PUBLICATIONS:
        if p.get("todo"):
            print(f"  !! publication '{p['slug']}' has placeholder details: edit PUBLICATIONS in content.py")


if __name__ == "__main__":
    main()

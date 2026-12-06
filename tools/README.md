# Profile art generator

The profile comes in two editions, and GitHub picks one from the visitor's theme:

| GitHub theme | Edition | Art folder |
| --- | --- | --- |
| dark | **Halo**: visor HUD, ring-world, mission log | `assets/halo/` |
| light | **Skyrim**: aurora, parchment, quest log | `assets/skyrim/` |

Each image in `README.md` is a `<picture>`: the `<source media="(prefers-color-scheme: dark)">` points at the
Halo file and the `<img>` at the Skyrim file with the same name. Every image is original SVG made by these
scripts. Text is converted to vector paths, so the art looks the same on every machine.

| File | What it does | When it runs |
| --- | --- | --- |
| `content.py` | **All the words**: name, quests, publications, medals, skills, section titles | edited by you |
| `build_assets.py` | builds both editions (calls `halo.py` and `skyrim.py`) | by you, after editing `content.py` |
| `service_record.py` | `halo/stats.svg` and `skyrim/stats.svg` (live GitHub stats) | daily, by `.github/workflows/profile.yml` |
| `preview.py` | renders `README.md` to `preview-dark.html` and `preview-light.html` (needs pandoc) | by you |
| `common.py`, `svgkit.py` | shared fonts, palette and drawing helpers | |

```powershell
pip install fonttools pillow
python tools/build_assets.py
python tools/service_record.py
python tools/preview.py
```

- **Add a publication, quest or medal:** add an entry to `PUBLICATIONS`, `QUESTS` or `MEDALS` in `content.py`,
  run `build_assets.py`, then copy one of the matching `<picture>` blocks in `README.md` and change the file name.
- **Portrait:** the profile panel uses the photo named in `PORTRAIT`, as a hologram (Halo) and a sepia
  engraving (Skyrim). Set `PORTRAIT = None` to use an emblem instead. The photo itself stays out of git (`.gitignore`).
- **Ranks:** `service_record.py` turns contributions over the last 12 months into a military rank (Halo) and a
  title (Skyrim). Both lists use the same thresholds.
- **Fonts:** TeX Gyre Pagella and Heros Condensed, under the GUST Font License (`fonts/GUST-FONT-LICENSE.txt`).
  The chamfered HUD lettering is an original stroke font in `svgkit.py`.

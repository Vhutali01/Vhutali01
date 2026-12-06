# Profile art generator

Every image in `../assets` is original SVG artwork made by these scripts.
Text is converted to vector paths, so the art looks the same on every machine.

| Script | Makes | When it runs |
| --- | --- | --- |
| `build_assets.py` | banner, transmission, headers, dossier, quest cards, publication scrolls, skill constellations, commendations, footer | by you, after editing its `CONTENT` section |
| `service_record.py` | `service-record.svg` (live GitHub stats) | daily, by `.github/workflows/profile.yml` |

```powershell
pip install fonttools pillow
python tools/build_assets.py
python tools/service_record.py
```

- **Add a publication, quest or medal:** add an entry to `PUBLICATIONS`, `QUESTS` or `MEDALS` in
  `build_assets.py`, run it, then add the matching `<img>` line to `README.md`.
- **Portrait:** the dossier uses a hologram-style version of the photo named in `PORTRAIT`.
  Set `PORTRAIT = None` to use an emblem instead. The original photo stays out of git (`.gitignore`).
- **Fonts:** TeX Gyre Pagella and Heros Condensed, under the GUST Font License (`fonts/GUST-FONT-LICENSE.txt`).
  The chamfered HUD lettering is an original stroke font in `svgkit.py`.

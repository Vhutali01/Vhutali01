"""Local preview of the profile in both editions (needs pandoc on PATH).

    python tools/preview.py     ->  tools/preview-dark.html (Halo), tools/preview-light.html (Skyrim)

Serve the repo folder (python -m http.server) and open the two files. The dragon is fetched from
the `output` branch, so it only appears once the repository is public.
"""
import re
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", str(root / "README.md")],
                      capture_output=True, text=True, encoding="utf-8", check=True).stdout
html = html.replace("https://raw.githubusercontent.com/Vhutali01/Vhutali01/main/", "../")
html = re.sub(r'src="assets/', 'src="../assets/', html)
for theme, bg, fg, border, media in (("dark", "#0d1117", "#e6edf3", "#30363d", "all"),
                                     ("light", "#ffffff", "#1f2328", "#d1d9e0", "not all")):
    page = html.replace('media="(prefers-color-scheme: dark)"', f'media="{media}"')
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>preview {theme}</title><style>
body{{margin:0;background:{bg};color:{fg};font:16px/1.5 -apple-system,Segoe UI,Helvetica,Arial,sans-serif}}
.box{{max-width:880px;margin:24px auto;border:1px solid {border};border-radius:6px;padding:32px}}
img{{max-width:100%;vertical-align:middle}} a{{color:#4493f8}} p{{margin:0 0 16px}} details{{margin-bottom:16px}}
</style></head><body><div class="box">{page}</div></body></html>"""
    (root / "tools" / f"preview-{theme}.html").write_text(doc, encoding="utf-8")
print("ok")

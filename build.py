"""Baut td-h9.html aus src/app.html und bettet die Schrift DA6NEL Mono ein. Braucht nur Python 3."""
import base64
from pathlib import Path

root = Path(__file__).resolve().parent
html = (root / "src/app.html").read_text(encoding="utf-8")
for key, cut in (("REG", "Regular"), ("BOLD", "Bold")):
    font = (root / f"src/schrift/DA6NELMono-{cut}.woff2").read_bytes()
    html = html.replace(f"@@{key}@@", "data:font/woff2;base64," + base64.b64encode(font).decode())
(root / "td-h9.html").write_text(html, encoding="utf-8", newline="\n")
print("td-h9.html gebaut")

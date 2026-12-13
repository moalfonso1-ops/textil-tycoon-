.
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent
source = root / "www" / "textil_tycoon_icon(1).png"
res = root / "android/app/src/main/res"

if not source.exists():
    raise SystemExit("No se encontró la imagen del icono")

img = Image.open(source).convert("RGBA")
side = min(img.size)
left = (img.width - side) // 2
top = (img.height - side) // 2
img = img.crop((left, top, left + side, top + side))

sizes = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192
}

for folder, size in sizes.items():
    path = res / folder
    path.mkdir(parents=True, exist_ok=True)
    icon = img.resize((size, size), Image.Resampling.LANCZOS)
    icon.save(path / "ic_launcher.png")
    icon.save(path / "ic_launcher_round.png")

foreground = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
art = img.copy()
art.thumbnail((310, 310), Image.Resampling.LANCZOS)
foreground.alpha_composite(
    art,
    ((432 - art.width) // 2, (432 - art.height) // 2)
)

drawable = res / "drawable"
drawable.mkdir(parents=True, exist_ok=True)
foreground.save(drawable / "textil_tycoon_launcher_foreground.png")

adaptive = res / "mipmap-anydpi-v26"
adaptive.mkdir(parents=True, exist_ok=True)

xml = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@drawable/textil_tycoon_launcher_foreground"/>
</adaptive-icon>
"""

(adaptive / "ic_launcher.xml").write_text(xml)
(adaptive / "ic_launcher_round.xml").write_text(xml)

values = res / "values"
values.mkdir(parents=True, exist_ok=True)
(values / "ic_launcher_background.xml").write_text(
    """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">#087BE6</color>
</resources>
"""
)

print("Iconos de Textil Tycoon generados correctamente")

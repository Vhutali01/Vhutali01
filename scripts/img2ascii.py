import sys
from PIL import Image, ImageOps, ImageFilter, ImageEnhance

CHARS = " .:-=+*#%@"[::-1]  # dense(dark) -> sparse(light)

def to_ascii(path, width=80, out_path=None, crop_box=None):
    img = Image.open(path).convert("L")
    if crop_box:
        img = img.crop(crop_box)
    img = img.filter(ImageFilter.GaussianBlur(radius=1.2))
    img = ImageOps.autocontrast(img, cutoff=2)
    w, h = img.size
    aspect = h / w
    new_h = int(aspect * width * 0.5)  # correct for character cell aspect ratio
    img = img.resize((width, new_h), Image.LANCZOS)
    pixels = img.getdata()
    n = len(CHARS) - 1
    chars = [CHARS[pixel * n // 255] for pixel in pixels]
    lines = []
    for i in range(0, len(chars), width):
        lines.append("".join(chars[i:i + width]))
    result = "\n".join(lines)
    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(result)
    return result

if __name__ == "__main__":
    path = sys.argv[1]
    width = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    out = sys.argv[3] if len(sys.argv) > 3 else None
    box = None
    if len(sys.argv) > 4:
        box = tuple(int(v) for v in sys.argv[4].split(","))
    print(to_ascii(path, width, out, box))

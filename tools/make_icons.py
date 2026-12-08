"""Generates the launcher app icons: icon-192.png, icon-512.png, icon-maskable-512.png.

Run from the repository root:  python tools/make_icons.py
Needs Pillow (pip install pillow).
"""
from PIL import Image, ImageDraw

BG = (11, 15, 20, 255)
CYAN = (34, 211, 238, 255)
PURPLE = (139, 92, 246, 255)


def draw_mark(size, pad_ratio=0.0):
    """Rounded-square app mark: dark tile, cyan bar, purple bar, cyan dot."""
    ss = 4  # supersample for smooth edges
    S = size * ss
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=BG)

    pad = int(S * pad_ratio)
    box = [pad, pad, S - pad, S - pad]
    w = box[2] - box[0]

    bar_w = int(w * 0.20)
    bar_h = int(w * 0.52)
    gap = int(w * 0.10)
    left_x = box[0] + int(w * 0.22)
    top_y = box[1] + int(w * 0.24)
    r = int(bar_w * 0.42)

    d.rounded_rectangle([left_x, top_y, left_x + bar_w, top_y + bar_h], radius=r, fill=CYAN)
    d.rounded_rectangle([left_x + bar_w + gap, top_y, left_x + 2 * bar_w + gap, top_y + bar_h],
                        radius=r, fill=PURPLE)

    dot_d = int(w * 0.18)
    dot_x = box[0] + int(w * 0.22)
    dot_y = top_y + bar_h + int(w * 0.10)
    d.ellipse([dot_x, dot_y, dot_x + dot_d, dot_y + dot_d], fill=CYAN)

    return img.resize((size, size), Image.LANCZOS).convert("RGB")


def main():
    draw_mark(192).save("icon-192.png", "PNG", optimize=True)
    draw_mark(512).save("icon-512.png", "PNG", optimize=True)
    draw_mark(512, pad_ratio=0.14).save("icon-maskable-512.png", "PNG", optimize=True)
    print("icons written")


if __name__ == "__main__":
    main()

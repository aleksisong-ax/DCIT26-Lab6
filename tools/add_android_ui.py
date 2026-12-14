"""Add realistic Android system UI to the app screenshots:
- top: status bar (clock + wifi/signal/battery icons) blended into the header color
- bottom: gesture-navigation bar with the pill, blended into the footer color
Bands are drawn at 4x and downscaled for smooth anti-aliased edges."""
from PIL import Image, ImageDraw, ImageFont

TOP_H = 84    # 28 dp @3x status bar
BOT_H = 140   # gesture nav area
SS = 4        # supersample factor

HEADER = (79, 70, 229, 255)    # #4F46E5 — matches styles.header / styles.screen
FOOTER = (30, 41, 59, 255)     # #1E293B — matches styles.footer
WHITE = (255, 255, 255, 255)
FONT_PATH = "/home/user/fonts/Roboto-var.ttf"


def font(size, weight=500):
    f = ImageFont.truetype(FONT_PATH, size)
    try:
        f.set_variation_by_axes([weight, 100])
    except Exception:
        pass
    return f


def status_bar_layer(w):
    """Draw the Android status bar at SS scale, return downscaled RGBA image."""
    W, H = w * SS, TOP_H * SS
    im = Image.new("RGBA", (W, H), HEADER)
    d = ImageDraw.Draw(im)
    cy = H // 2

    # clock, left side (Android shows time top-left)
    t = "12:30"
    ft = font(34 * SS, weight=500)
    tb = d.textbbox((0, 0), t, font=ft)
    d.text((54 * SS - tb[0], cy - (tb[3] - tb[1]) // 2 - tb[1]), t, font=ft, fill=WHITE)

    # right cluster: wifi, signal, battery (battery at the far right)
    right = (w - 54) * SS

    # battery: outline + ~75% fill + nub
    bw, bh, b = 40 * SS, 20 * SS, 3 * SS
    bx1, by1 = right - bw, cy - bh // 2
    bx2, by2 = right, cy + bh // 2
    d.rounded_rectangle([bx1, by1, bx2, by2], radius=6 * SS, outline=WHITE, width=b)
    d.rounded_rectangle([bx1 + b, cy - (bh - 2 * b) // 2,
                         bx1 + b + int((bw - 2 * b) * 0.75),
                         cy + (bh - 2 * b) // 2], radius=3 * SS, fill=WHITE)
    d.rounded_rectangle([bx2 + 2 * SS, cy - 4 * SS, bx2 + 7 * SS, cy + 4 * SS],
                        radius=2 * SS, fill=WHITE)

    # signal: 4 ascending bars (last one dimmed, like a weak 4th bar)
    sw, gap = 7 * SS, 4 * SS
    sx = bx1 - 14 * SS - (4 * sw + 3 * gap)
    for i, hgt in enumerate((9, 14, 19, 24)):
        x0 = sx + i * (sw + gap)
        y1 = cy + 12 * SS - hgt * SS
        col = WHITE if i < 3 else (255, 255, 255, 140)
        d.rounded_rectangle([x0, y1, x0 + sw, cy + 12 * SS], radius=2 * SS, fill=col)

    # wifi: three arcs + dot, right-aligned left of the signal bars
    cx = sx - 14 * SS - 18 * SS
    base = cy + 10 * SS
    for r in (9, 15, 21):
        r *= SS
        d.arc([cx - r, base - 2 * r, cx + r, base], start=180, end=360,
              fill=WHITE, width=4 * SS)
    d.ellipse([cx - 3.5 * SS, base - 7 * SS, cx + 3.5 * SS, base], fill=WHITE)

    return im.resize((w, TOP_H), Image.LANCZOS)


def nav_bar_layer(w):
    """Gesture navigation bar: dark band + centered white pill, at SS scale."""
    W, H = w * SS, BOT_H * SS
    im = Image.new("RGBA", (W, H), FOOTER)
    d = ImageDraw.Draw(im)
    pw, ph = 320 * SS, 14 * SS
    x0 = (W - pw) // 2
    y0 = (H - ph) // 2 + 4 * SS
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=ph // 2, fill=WHITE)
    return im.resize((w, BOT_H), Image.LANCZOS)


def process(path):
    orig = Image.open(path).convert("RGB")
    w, h = orig.size
    canvas = Image.new("RGB", (w, TOP_H + h + BOT_H))
    canvas.paste(status_bar_layer(w), (0, 0))
    canvas.paste(orig, (0, TOP_H))
    canvas.paste(nav_bar_layer(w), (0, TOP_H + h))
    canvas.save(path, "PNG")
    print(f"{path}: {w}x{h} -> {w}x{TOP_H + h + BOT_H} (android UI added)")


if __name__ == "__main__":
    base = "/home/user/profile-card/screenshots"
    process(f"{base}/1-top-of-screen.png")
    process(f"{base}/2-scrolled-content.png")

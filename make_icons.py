from PIL import Image, ImageDraw

PURPLE = (103, 80, 164, 255)
WHITE = (255, 255, 255, 255)

def draw_icon(S):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = int(S * 0.22)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=r, fill=PURPLE)

    cx = S / 2
    w = S * 0.26
    top = S * 0.22
    bottom = S * 0.52
    stroke = max(2, int(S * 0.05))

    # mic body (capsule)
    d.rounded_rectangle([cx - w / 2, top, cx + w / 2, bottom],
                        radius=w / 2, fill=WHITE)

    # holder (U arc)
    ax0, ay0 = cx - w * 1.05, S * 0.30
    ax1, ay1 = cx + w * 1.05, S * 0.66
    d.arc([ax0, ay0, ax1, ay1], start=10, end=170, fill=WHITE, width=stroke)

    # stand
    d.line([cx, S * 0.66, cx, S * 0.75], fill=WHITE, width=stroke)
    # base
    d.line([cx - S * 0.11, S * 0.75, cx + S * 0.11, S * 0.75], fill=WHITE, width=stroke)

    return img

for size, name in [(192, "icon-192.png"), (512, "icon-512.png"), (180, "apple-touch-icon.png")]:
    draw_icon(size).save(name)
    print("wrote", name)

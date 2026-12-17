"""A tiny, earnest kitchen robot proudly holding a lopsided sourdough loaf.

Program-drawn with Pillow at 2x and downscaled to 1024x1024 for clean edges.
Writes /output/entry.png.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
OUT = 54, 38, 32          # warm dark outline
CREAM = 255, 243, 220
TEAL = 38, 166, 154
TEAL_D = 22, 110, 104
MINT = 168, 230, 207
ORANGE = 244, 130, 60
PINK = 250, 150, 150


def sc(box):
    return [v * S for v in box]


def main():
    img = Image.new("RGB", (W, W), CREAM)
    d = ImageDraw.Draw(img, "RGBA")

    # --- kitchen wall: warm vertical gradient + faint tiles ---
    for y in range(W):
        t = y / W
        d.line([(0, y), (W, y)], fill=(int(255 - 18 * t), int(240 - 42 * t), int(214 - 58 * t)))
    for x in range(0, 1025, 128):
        d.line(sc([x, 0, x, 760]), fill=(232, 196, 160, 90), width=3 * S)
    for y in range(0, 761, 128):
        d.line(sc([0, y, 1024, y]), fill=(232, 196, 160, 90), width=3 * S)

    # arched window, left, morning sun
    d.rounded_rectangle(sc([56, 84, 300, 430]), radius=110 * S, fill=(190, 226, 240), outline=OUT, width=7 * S)
    d.ellipse(sc([96, 130, 196, 230]), fill=(255, 205, 84), outline=OUT, width=5 * S)
    d.polygon([(v * S) for v in (62, 424, 294, 424, 294, 356, 214, 398, 136, 360, 62, 392)], fill=(140, 205, 160))
    d.line(sc([178, 92, 178, 430]), fill=OUT, width=6 * S)
    d.line(sc([60, 300, 296, 300]), fill=OUT, width=6 * S)
    # curtains
    for box in ([56, 84, 118, 300], [238, 84, 300, 300]):
        d.rounded_rectangle(sc(box), radius=28 * S, fill=(244, 130, 60, 235), outline=OUT, width=5 * S)

    # shelf with jars, right
    d.rectangle(sc([724, 252, 972, 274]), fill=(146, 92, 56), outline=OUT, width=5 * S)
    for i, (jx, col) in enumerate([(748, (250, 205, 120)), (826, (244, 150, 130)), (902, (168, 230, 207))]):
        d.rounded_rectangle(sc([jx, 176, jx + 56, 252]), radius=12 * S, fill=col, outline=OUT, width=5 * S)
        d.rectangle(sc([jx + 6, 158, jx + 50, 178]), fill=(120, 72, 44), outline=OUT, width=4 * S)
        d.ellipse(sc([jx + 14, 200, jx + 42, 228]), fill=(255, 248, 230), outline=OUT, width=3 * S)
    # hanging utensils
    for ux in (770, 850, 930):
        d.line(sc([ux, 320, ux, 392]), fill=OUT, width=6 * S)
        d.ellipse(sc([ux - 20, 388, ux + 20, 438]), fill=(196, 205, 214), outline=OUT, width=5 * S)

    # bunting across the top
    cols = [(244, 130, 60), (38, 166, 154), (255, 205, 84), (250, 150, 150)]
    pts = []
    for i in range(41):
        x = 330 + i * 9.2
        y = 66 + 34 * math.sin(i / 40 * math.pi)
        pts.append((x * S, y * S))
    d.line(pts, fill=OUT, width=4 * S)
    for i in range(8):
        x = 348 + i * 44
        y = 66 + 34 * math.sin((x - 330) / 368 * math.pi)
        d.polygon([(x * S, y * S), ((x + 36) * S, (y + 4) * S), ((x + 18) * S, (y + 52) * S)],
                  fill=cols[i % 4], outline=OUT)

    # --- counter ---
    d.rectangle(sc([0, 756, 1024, 1024]), fill=(176, 112, 66), outline=OUT, width=6 * S)
    d.rectangle(sc([0, 756, 1024, 792]), fill=(214, 152, 96))
    for y in (846, 922, 986):
        d.line(sc([0, y, 1024, y]), fill=(146, 88, 50), width=4 * S)
    # soft shadow under robot
    sh = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse(sc([330, 884, 720, 946]), fill=(70, 36, 18, 90))
    img.paste(Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(10 * S))).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # flour sack, left of robot
    d.rounded_rectangle(sc([118, 700, 268, 916]), radius=34 * S, fill=(250, 240, 218), outline=OUT, width=7 * S)
    d.polygon([(v * S) for v in (118, 742, 268, 742, 240, 700, 146, 700)], fill=(232, 214, 180), outline=OUT)
    d.ellipse(sc([158, 672, 232, 722]), fill=(255, 255, 255), outline=OUT, width=5 * S)  # flour mound
    # wheat emblem on sack
    d.line(sc([193, 856, 193, 778]), fill=(196, 140, 52), width=6 * S)
    for i in range(4):
        yy = 842 - i * 18
        d.line(sc([193, yy, 168, yy - 20]), fill=(196, 140, 52), width=6 * S)
        d.line(sc([193, yy, 218, yy - 20]), fill=(196, 140, 52), width=6 * S)

    # mixing bowl + eggs, right
    d.pieslice(sc([736, 726, 940, 950]), start=0, end=180, fill=(84, 150, 196), outline=OUT, width=7 * S)
    d.ellipse(sc([736, 790, 940, 852]), fill=(255, 250, 238), outline=OUT, width=6 * S)
    d.ellipse(sc([790, 796, 886, 842]), fill=(250, 232, 196), outline=OUT, width=4 * S)  # dough
    for ex in (958, 986):
        d.ellipse(sc([ex - 24, 856, ex + 24, 918]), fill=(255, 246, 228), outline=OUT, width=5 * S)
    # rolling pin
    d.rounded_rectangle(sc([700, 928, 920, 962]), radius=17 * S, fill=(226, 178, 120), outline=OUT, width=5 * S)
    d.rounded_rectangle(sc([664, 936, 706, 954]), radius=9 * S, fill=(146, 92, 56), outline=OUT, width=4 * S)
    d.rounded_rectangle(sc([914, 936, 956, 954]), radius=9 * S, fill=(146, 92, 56), outline=OUT, width=4 * S)

    # ================= ROBOT =================
    cx = 512
    # legs + shoes (tiny, on tiptoe with pride)
    for lx in (452, 540):
        d.rounded_rectangle(sc([lx, 806, lx + 34, 884]), radius=14 * S, fill=TEAL_D, outline=OUT, width=6 * S)
        d.rounded_rectangle(sc([lx - 14, 872, lx + 62, 912]), radius=18 * S, fill=ORANGE, outline=OUT, width=6 * S)
    # body
    d.rounded_rectangle(sc([396, 600, 628, 828]), radius=74 * S, fill=TEAL, outline=OUT, width=8 * S)
    # apron
    d.polygon([(v * S) for v in (446, 636, 578, 636, 600, 812, 424, 812)], fill=(255, 250, 240), outline=OUT)
    d.line(sc([446, 636, 512, 592]), fill=OUT, width=7 * S)
    d.line(sc([578, 636, 512, 592]), fill=OUT, width=7 * S)
    d.rounded_rectangle(sc([474, 726, 550, 786]), radius=14 * S, outline=(190, 170, 150), width=5 * S)  # pocket
    # flour handprint on apron
    d.ellipse(sc([452, 668, 492, 706]), fill=(255, 255, 255, 220))
    for fx, fy in [(452, 656), (466, 648), (480, 650), (492, 660)]:
        d.ellipse(sc([fx, fy, fx + 12, fy + 22]), fill=(255, 255, 255, 220))
    # heart light peeking above apron
    hx, hy = 512, 622
    d.polygon([(v * S) for v in (hx, hy + 22, hx - 22, hy - 4, hx - 10, hy - 18, hx, hy - 8, hx + 10, hy - 18, hx + 22, hy - 4)],
              fill=(244, 84, 96), outline=OUT)

    # arms raised, holding the loaf up (drawn before loaf, hands after)
    for (x1, y1, x2, y2) in [(420, 650, 336, 358), (604, 650, 698, 376)]:
        d.line(sc([x1, y1, x2, y2]), fill=TEAL_D, width=44 * S)
        d.line(sc([x1, y1, x2, y2]), fill=TEAL, width=30 * S)
        d.ellipse(sc([x1 - 30, y1 - 30, x1 + 30, y1 + 30]), fill=ORANGE, outline=OUT, width=6 * S)  # shoulder

    # head
    d.rounded_rectangle(sc([378, 330, 646, 606]), radius=96 * S, fill=MINT, outline=OUT, width=8 * S)
    # ear caps
    for ex in (352, 638):
        d.rounded_rectangle(sc([ex, 452, ex + 38, 530]), radius=16 * S, fill=ORANGE, outline=OUT, width=6 * S)
    # face screen
    d.rounded_rectangle(sc([410, 368, 614, 566]), radius=76 * S, fill=(255, 248, 232), outline=OUT, width=6 * S)
    # antenna with glowing bulb (chef-hat-ish tuft of flour beside it)
    d.line(sc([512, 332, 512, 272]), fill=OUT, width=9 * S)
    d.ellipse(sc([482, 216, 542, 276]), fill=(255, 205, 84), outline=OUT, width=6 * S)
    d.ellipse(sc([498, 230, 520, 252]), fill=(255, 240, 190))
    # flour dusting on head: white patches + specks
    rng = random.Random(7)
    for (fx, fy, fr) in [(420, 352, 34), (586, 366, 26), (452, 330, 22)]:
        d.ellipse(sc([fx - fr, fy - fr // 2, fx + fr, fy + fr // 2]), fill=(255, 255, 255, 235))
    for _ in range(46):
        fx, fy = rng.uniform(396, 628), rng.uniform(338, 596)
        r = rng.uniform(2, 6)
        d.ellipse(sc([fx - r, fy - r, fx + r, fy + r]), fill=(255, 255, 255, 200))
    # raised earnest eyebrows
    d.arc(sc([436, 404, 496, 448]), start=200, end=330, fill=OUT, width=9 * S)
    d.arc(sc([528, 404, 588, 448]), start=210, end=340, fill=OUT, width=9 * S)
    # big eyes looking up at the loaf
    for ex in (466, 558):
        d.ellipse(sc([ex - 34, 430, ex + 34, 508]), fill=(255, 255, 255), outline=OUT, width=6 * S)
        d.ellipse(sc([ex - 17, 438, ex + 17, 486]), fill=(40, 34, 44))
        d.ellipse(sc([ex - 8, 444, ex + 6, 460]), fill=(255, 255, 255))
        d.ellipse(sc([ex + 4, 468, ex + 13, 477]), fill=(255, 255, 255))
    # proud open smile + tongue
    d.pieslice(sc([468, 488, 556, 566]), start=8, end=172, fill=(122, 52, 44), outline=OUT, width=6 * S)
    d.pieslice(sc([492, 522, 532, 560]), start=0, end=180, fill=(250, 140, 150))
    # rosy cheeks, one dusted with flour
    d.ellipse(sc([418, 496, 466, 532]), fill=PINK + (215,))
    d.ellipse(sc([558, 496, 606, 532]), fill=PINK + (215,))
    d.ellipse(sc([566, 492, 602, 518]), fill=(255, 255, 255, 200))
    # proud sweat drop of effort
    d.polygon([(v * S) for v in (640, 392, 620, 434, 660, 434)], fill=(120, 200, 240), outline=OUT)
    d.ellipse(sc([618, 424, 662, 458]), fill=(120, 200, 240), outline=OUT, width=4 * S)

    # ================= THE LOPSIDED LOAF =================
    # Held high above the head so the proud face stays fully visible, and
    # tilting hard: the right side bulges and droops, the left stays small.
    # That asymmetry is the whole joke, readable at thumbnail size.
    loaf = [(330, 330), (314, 254), (368, 184), (480, 142), (606, 146), (702, 196),
            (750, 286), (716, 366), (632, 404), (500, 400), (398, 378)]
    d.polygon([(x * S, y * S) for x, y in loaf], fill=(216, 140, 62), outline=OUT, width=8 * S)
    inner = [(x + (512 - x) * 0.10, y + (268 - y) * 0.12) for x, y in loaf]
    d.polygon([(x * S, y * S) for x, y in inner], fill=(236, 172, 92))
    # golden top sheen, heavier on the bulge
    d.ellipse(sc([388, 152, 664, 272]), fill=(248, 196, 118, 200))
    d.ellipse(sc([638, 184, 740, 318]), fill=(200, 118, 48, 160))  # overbaked bulge side
    # sourdough scoring slashes, sliding downhill with the tilt
    for i, (sx, sy) in enumerate([(414, 214), (502, 198), (590, 208)]):
        d.arc(sc([sx - 52, sy - 26, sx + 52, sy + 40]), start=200, end=340,
              fill=(255, 240, 208), width=13 * S)
        d.arc(sc([sx - 52, sy - 20, sx + 52, sy + 46]), start=200, end=340,
              fill=(168, 96, 38), width=5 * S)
    # flour dusting + cracks on crust
    for _ in range(70):
        fx, fy = rng.uniform(340, 726), rng.uniform(156, 380)
        if ((fx - 528) / 208) ** 2 + ((fy - 268) / 124) ** 2 < 1:
            r = rng.uniform(2, 7)
            d.ellipse(sc([fx - r, fy - r, fx + r, fy + r]), fill=(255, 248, 230, 170))
    # a little steam heart rising off the loaf
    for (sx, sy, ss) in [(420, 104, 15), (548, 82, 19), (656, 110, 14)]:
        d.polygon([(v * S) for v in (sx, sy + ss, sx - ss, sy - ss // 3, sx - ss // 2, sy - ss,
                                     sx, sy - ss // 2, sx + ss // 2, sy - ss, sx + ss, sy - ss // 3)],
                  fill=(250, 150, 160, 225), outline=OUT)
    # hands gripping the loaf sides
    for (hx2, hy2) in [(334, 354), (702, 372)]:
        d.ellipse(sc([hx2 - 34, hy2 - 34, hx2 + 34, hy2 + 34]), fill=MINT, outline=OUT, width=7 * S)
        for fi in range(3):
            d.arc(sc([hx2 - 26 + fi * 18, hy2 - 30, hx2 - 2 + fi * 18, hy2 + 6]),
                  start=180, end=360, fill=OUT, width=5 * S)
        d.ellipse(sc([hx2 - 20, hy2 - 26, hx2 + 14, hy2 - 2]), fill=(255, 255, 255, 210))  # floury hand

    # sparkles of pride around the loaf
    for (sx, sy, ss) in [(262, 240, 26), (786, 258, 30), (730, 130, 22), (300, 116, 20), (822, 470, 20)]:
        d.polygon([(v * S) for v in (sx, sy - ss, sx + ss // 4, sy - ss // 4, sx + ss, sy,
                                     sx + ss // 4, sy + ss // 4, sx, sy + ss, sx - ss // 4, sy + ss // 4,
                                     sx - ss, sy, sx - ss // 4, sy - ss // 4)],
                  fill=(255, 205, 84), outline=OUT)
    # scattered flour on the counter
    for _ in range(60):
        fx, fy = rng.uniform(40, 984), rng.uniform(800, 1000)
        r = rng.uniform(2, 9)
        d.ellipse(sc([fx - r, fy - r // 2, fx + r, fy + r // 2]), fill=(255, 252, 244, 190))

    # Downscale from the 2x canvas: gate wants exactly 1024x1024, <= 1 MiB.
    img = img.resize((1024, 1024), Image.LANCZOS)
    assert img.size == (1024, 1024)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)


if __name__ == "__main__":
    main()

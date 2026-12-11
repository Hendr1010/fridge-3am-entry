#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

A stick of butter sunbathes under the fridge bulb at 3 a.m. while its
ice-cube companion melts beside it. Pure-stdlib raster drawing, one
1024x1024 PNG written to /output/entry.png (falls back to ./entry.png
when /output is not writable, for local runs).
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def blend(x, y, rgb, a=1.0):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if a >= 1.0:
            px[i], px[i + 1], px[i + 2] = rgb
        else:
            px[i] = int(px[i] * (1 - a) + rgb[0] * a)
            px[i + 1] = int(px[i + 1] * (1 - a) + rgb[1] * a)
            px[i + 2] = int(px[i + 2] * (1 - a) + rgb[2] * a)


def rect(x0, y0, x1, y1, rgb, a=1.0):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            blend(x, y, rgb, a)


def ellipse(cx, cy, rx, ry, rgb, a=1.0):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                blend(x, y, rgb, a)


def polygon(pts, rgb, a=1.0):
    ys = [p[1] for p in pts]
    for y in range(max(0, int(min(ys))), min(H, int(max(ys)) + 1)):
        nodes = []
        n = len(pts)
        for i in range(n):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                blend(x, y, rgb, a)


def line(x1, y1, x2, y2, w, rgb, a=1.0):
    steps = max(2, int(math.hypot(x2 - x1, y2 - y1)))
    r = w / 2
    for s in range(steps + 1):
        t = s / steps
        ellipse(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, r, r, rgb, a)


def rrect(x0, y0, x1, y1, r, rgb, a=1.0):
    rect(x0 + r, y0, x1 - r, y1, rgb, a)
    rect(x0, y0 + r, x1, y1 - r, rgb, a)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)):
        ellipse(cx, cy, r, r, rgb, a)


def outline_rrect(x0, y0, x1, y1, r, w, rgb, a=1.0):
    line(x0 + r, y0, x1 - r, y0, w, rgb, a)
    line(x0 + r, y1, x1 - r, y1, w, rgb, a)
    line(x0, y0 + r, x0, y1 - r, w, rgb, a)
    line(x1, y0 + r, x1, y1 - r, w, rgb, a)
    for cx, cy, a0 in ((x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270),
                       (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90)):
        for d in range(0, 91, 3):
            t = math.radians(a0 + d)
            ellipse(cx + r * math.cos(t), cy + r * math.sin(t), w / 2, w / 2, rgb, a)


INK = (38, 44, 66)
BUTTER = (255, 214, 84)
BUTTER_D = (240, 178, 52)
BUTTER_L = (255, 236, 150)


def scene():
    # --- fridge interior: dark blue gradient, walls, back panel
    for y in range(H):
        t = y / H
        c = (int(16 + 22 * t), int(28 + 30 * t), int(54 + 34 * t))
        rect(0, y, W, y + 1, c)
    rect(70, 60, 954, 964, (30, 48, 82))            # back wall
    polygon([(0, 0), (70, 60), (70, 964), (0, 1024)], (20, 34, 60))
    polygon([(1024, 0), (954, 60), (954, 964), (1024, 1024)], (20, 34, 60))
    polygon([(0, 0), (1024, 0), (954, 60), (70, 60)], (24, 40, 70))
    rect(70, 60, 954, 70, (90, 130, 170))
    rect(70, 954, 954, 964, (90, 130, 170))

    # faint back-wall shelf shadows + dim neighbours (kept dark on purpose)
    rect(90, 330, 934, 344, (52, 76, 112))          # upper shelf
    rect(90, 344, 934, 352, (24, 38, 64))
    # milk carton, asleep, far left
    polygon([(140, 330), (140, 215), (185, 178), (230, 215), (230, 330)], (58, 82, 118))
    polygon([(140, 215), (185, 178), (230, 215)], (74, 102, 142))
    ellipse(185, 262, 26, 30, (86, 118, 158))
    line(168, 258, 180, 258, 5, INK)                # closed eyes
    line(192, 258, 204, 258, 5, INK)
    # jam jar right, lid on, watching
    rrect(790, 222, 890, 330, 18, (84, 44, 66))
    rect(782, 196, 898, 224, (150, 60, 70))
    ellipse(822, 272, 9, 12, (240, 235, 220))
    ellipse(858, 272, 9, 12, (240, 235, 220))
    ellipse(824, 276, 4, 5, INK)
    ellipse(856, 276, 4, 5, INK)
    # eggs in a tray, far right upper
    for i, ex in enumerate((700, 748)):
        ellipse(ex, 300, 22, 30, (196, 188, 168))

    # --- the bulb: the butter's personal sun
    rect(492, 60, 532, 96, (120, 130, 150))         # socket
    for r, a in ((150, 0.10), (110, 0.14), (76, 0.20), (50, 0.30)):
        ellipse(512, 150, r, r, (255, 224, 140), a)  # glow halo
    ellipse(512, 150, 40, 48, (255, 240, 190))
    ellipse(512, 150, 40, 48, (255, 214, 110), 0.35)
    ellipse(498, 132, 13, 18, (255, 255, 240))
    # light cone down to the shelf
    polygon([(478, 180), (546, 180), (830, 700), (194, 700)], (255, 220, 130), 0.13)
    polygon([(490, 180), (534, 180), (720, 700), (304, 700)], (255, 226, 150), 0.13)

    # --- main shelf the sunbather owns
    rect(70, 700, 954, 716, (96, 138, 178))
    rect(70, 716, 954, 730, (30, 48, 80))
    ellipse(512, 706, 360, 26, (255, 226, 150), 0.35)   # warm pool of light

    # lower shelf hints: a sleeping leftover tub in the dark
    rect(70, 900, 954, 914, (52, 76, 112))
    rrect(150, 806, 330, 900, 14, (44, 64, 96))
    rect(140, 788, 340, 810, (60, 84, 120))
    line(205, 848, 228, 848, 6, (140, 170, 205))
    line(255, 848, 278, 848, 6, (140, 170, 205))
    rrect(700, 820, 820, 900, 12, (40, 58, 88))     # bottle silhouette
    rect(742, 772, 778, 824, (40, 58, 88))

    # --- striped beach towel on the shelf, front edge hanging into view
    polygon([(218, 712), (716, 712), (758, 648), (268, 648)], (226, 84, 84))
    for i in range(5):
        x = 282 + i * 92
        polygon([(x, 712), (x + 42, 712), (x + 84, 648), (x + 44, 648)], (250, 244, 230))
    # peeled foil wrapper the butter escaped from, crumpled at its head
    polygon([(196, 700), (262, 656), (300, 700)], (168, 178, 196))
    polygon([(232, 700), (282, 640), (316, 700)], (196, 206, 222))
    line(262, 656, 252, 700, 5, (130, 142, 162))

    # --- the butter: reclined stick, sunglasses, arms behind head
    # body: a thick slab tilted head-up (head at left, feet right)
    polygon([(318, 576), (646, 630), (632, 700), (300, 652)], BUTTER)
    polygon([(318, 576), (646, 630), (642, 656), (306, 606)], BUTTER_L)
    polygon([(300, 652), (632, 700), (632, 700), (300, 700)], BUTTER_D)
    ellipse(314, 614, 30, 40, BUTTER)               # head end
    ellipse(640, 666, 20, 34, BUTTER)
    line(330, 584, 620, 636, 6, (255, 244, 190))    # glossy top edge
    # melting drips off the front edge, pooling on the shelf
    for dx, dl in ((384, 22), (474, 30), (562, 18)):
        yy = 662 + (dx - 320) // 8
        rrect(dx, yy, dx + 17, yy + dl, 8, BUTTER_L)
    ellipse(478, 714, 104, 11, BUTTER_L, 0.85)      # melt puddle
    # arms folded behind the head
    line(332, 592, 286, 544, 18, BUTTER_D)
    line(286, 544, 338, 528, 18, BUTTER_D)
    line(358, 598, 322, 540, 16, BUTTER)
    ellipse(340, 528, 12, 10, BUTTER_D)
    # crossed legs at the foot end
    line(628, 652, 692, 616, 17, BUTTER_D)
    line(692, 616, 704, 632, 17, BUTTER_D)
    line(624, 686, 688, 680, 17, BUTTER)
    ellipse(704, 632, 14, 11, BUTTER_D)
    ellipse(694, 680, 14, 11, BUTTER)
    # sunglasses: two dark lenses + bridge, tilted with the head
    ellipse(304, 600, 24, 19, (24, 26, 40))
    ellipse(354, 609, 24, 19, (24, 26, 40))
    line(327, 602, 331, 604, 8, (24, 26, 40))
    line(293, 591, 309, 598, 7, (200, 220, 240))     # lens glints
    line(343, 600, 359, 607, 7, (200, 220, 240))
    # smug little smile + rosy cheeks
    for d in range(200, 341, 6):
        t = math.radians(d)
        ellipse(330 + 18 * math.cos(t), 624 + 14 * math.sin(t), 3.6, 3.6, (150, 96, 30))
    ellipse(288, 628, 13, 9, (255, 150, 110), 0.8)
    ellipse(372, 638, 13, 9, (255, 150, 110), 0.8)
    # a tiny paper umbrella stuck in the butter (the full resort look)
    line(516, 640, 566, 512, 7, (240, 240, 235))
    polygon([(566, 486), (650, 548), (612, 556), (578, 534), (544, 556), (508, 548)],
            (240, 96, 110))
    polygon([(566, 486), (612, 556), (578, 534)], (252, 170, 180))
    ellipse(566, 484, 8, 8, (255, 214, 84))

    # --- ice-cube companion: melting, deeply regretting this
    ellipse(812, 712, 96, 16, (150, 205, 240), 0.75)   # its puddle
    rrect(762, 596, 862, 700, 26, (168, 218, 248))
    rrect(762, 596, 862, 640, 26, (205, 238, 252))
    outline_rrect(762, 596, 862, 700, 26, 6, (110, 170, 215))
    line(786, 612, 812, 636, 8, (235, 250, 255), 0.9)  # frost shine
    for dx, dl in ((776, 26), (838, 36)):              # drips
        rrect(dx, 690, dx + 13, 690 + dl, 6, (168, 218, 248))
    # worried face: raised brows, side-eye at the butter, wobbly mouth
    line(786, 640, 804, 634, 6, INK)
    line(822, 634, 840, 640, 6, INK)
    ellipse(796, 656, 8, 10, (255, 255, 255))
    ellipse(832, 656, 8, 10, (255, 255, 255))
    ellipse(791, 658, 4, 5, INK)                       # pupils toward butter
    ellipse(827, 658, 4, 5, INK)
    for i in range(28):
        x = 800 + i
        y = 682 + int(4 * math.sin(i / 4.5))
        ellipse(x, y, 3, 3, INK)
    ellipse(772, 674, 10, 7, (255, 150, 130), 0.6)     # heat flush

    # heat shimmer over the butter + sparkles in the cone
    for sx, sy in ((430, 520), (512, 470), (600, 540)):
        for i in range(34):
            x = sx + int(7 * math.sin(i / 5.0))
            blend(x, sy - i, (255, 230, 160), 0.8)
            blend(x + 1, sy - i, (255, 230, 160), 0.5)
    for sx, sy, s in ((380, 300, 13), (650, 330, 11), (512, 262, 15), (300, 430, 9), (720, 450, 9)):
        line(sx - s, sy, sx + s, sy, 5, (255, 240, 190))
        line(sx, sy - s, sx, sy + s, 5, (255, 240, 190))

    # tiny wall clock on the back panel: hands at 3
    ellipse(872, 120, 34, 34, (225, 232, 240))
    ellipse(872, 120, 34, 34, (90, 120, 155), 0.25)
    line(872, 120, 872, 98, 6, INK)                    # minute hand up
    line(872, 120, 894, 120, 6, INK)                   # hour hand at 3
    ellipse(872, 120, 5, 5, (220, 80, 80))

    # vignette: darken corners so the bulb pool owns the frame
    for y in range(H):
        for x in range(0, W, 2):
            d = math.hypot(x - 512, y - 470) / 760
            if d > 0.72:
                a = min(0.42, (d - 0.72) * 0.9)
                blend(x, y, (4, 8, 20), a)
                blend(x + 1, y, (4, 8, 20), a)


def write_png(path):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)
        raw += px[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def main():
    scene()
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        write_png(out)
    except OSError:
        write_png("entry.png")


if __name__ == "__main__":
    main()

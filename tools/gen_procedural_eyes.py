#!/usr/bin/env python3
# v55 方案2：程序化复刻博主/效果图的宽圆角方块眼睛（120 画布，运行时放大到 pair≈161）。
# 22 情绪各生成一段循环 GIF（白眼睛+透明底），并抽 睁/半/闭/半 四帧 A8 供待机眨眼。
import os, math
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GIFDIR = os.path.join(ROOT, "main", "display", "xiaorui_gifs")
W = H = 120
EW, EH, RAD, GAP = 45, 50, 10, 10
PAIR = EW * 2 + GAP
X0 = (W - PAIR) // 2
Y0 = (H - EH) // 2

ARC = {"happy", "laughing", "loving", "kissy", "delicious", "funny", "silly"}
SLANT = {"angry", "cool", "confident"}
TALL = {"shocked", "surprised", "wakeup"}
HALF = {"sleepy", "relaxed", "thinking", "confused"}
DROOP = {"sad", "crying", "embarrassed"}


def draw_eye(d, x, y, w, h, r, kind, closed=False, half=False, wink=False):
    if closed or wink:
        d.rounded_rectangle([x, y + h // 2 - 3, x + w, y + h // 2 + 3], radius=3, fill=255)
        return
    if half:
        h = h // 2
        y = y + h // 2
    if kind == "arc":
        # ∩ 形：粗弧
        d.arc([x, y, x + w, y + h * 2], 180, 360, fill=255, width=max(6, h // 4))
        return
    if kind == "tall":
        h = int(h * 1.2); y = y - int(h * 0.1); r = int(r * 1.8)
    if kind == "slant":
        # 内低外高：用多边形近似斜切圆角块
        d.polygon([(x, y + 6), (x + w, y), (x + w, y + h), (x, y + h)], fill=255)
        return
    if kind == "droop":
        d.polygon([(x, y), (x + w, y + 6), (x + w, y + h), (x, y + h)], fill=255)
        return
    d.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=255)


def frame(kind, closed=False, half=False, wink=False):
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)
    draw_eye(d, X0, Y0, EW, EH, RAD, kind, closed, half, False)
    draw_eye(d, X0 + EW + GAP, Y0, EW, EH, RAD, kind, closed, half, wink)
    return im


def save_gif(path, masks, durations):
    rgba = []
    for m in masks:
        a = m
        col = Image.new("RGBA", (W, H), (255, 255, 255, 0))
        col.putalpha(a)
        rgba.append(col)
    pal = rgba[0].convert("P", palette=Image.ADAPTIVE, colors=16)
    out = []
    for f in rgba:
        q = f.convert("RGB").quantize(palette=pal, dither=Image.NONE)
        mask = f.split()[3].point(lambda v: 255 if v < 128 else 0)
        q.paste(255, mask)
        out.append(q)
    out[0].save(path, save_all=True, append_images=out[1:], duration=durations,
                loop=0, transparency=255, disposal=2, optimize=False)


def kind_of(name):
    if name in ARC: return "arc"
    if name in SLANT: return "slant"
    if name in TALL: return "tall"
    if name in HALF: return "half"
    if name in DROOP: return "droop"
    return "rect"


NAMES = ["angry", "confident", "confused", "cool", "crying", "delicious", "embarrassed",
         "funny", "happy", "kissy", "laughing", "loving", "neutral", "relaxed", "sad",
         "shocked", "silly", "sleepy", "surprised", "thinking", "wakeup", "winking"]

for name in NAMES:
    kind = kind_of(name)
    masks, durs = [], []
    for i in range(20):
        closed = (i == 8)
        half = (i in (7, 9))
        wink = (name == "winking" and i >= 4)
        masks.append(frame(kind, closed, half, wink))
        durs.append(40 if not (closed or half) else 70)
    save_gif(os.path.join(GIFDIR, name + ".gif"), masks, durs)

# 待机眨眼 A8（默认宽方块）
OUTC = os.path.join(ROOT, "main", "display", "xiaorui_blink_assets.c")
OUTH = os.path.join(ROOT, "main", "display", "xiaorui_blink_assets.h")
frames = [("open", frame("rect")), ("half", frame("rect", half=True)),
          ("closed", frame("rect", closed=True)), ("half2", frame("rect", half=True))]
with open(OUTH, "w") as f:
    f.write("// 由 tools/gen_procedural_eyes.py 生成，勿手改\n#pragma once\n#include \"lvgl.h\"\n")
    for nm, _ in frames:
        f.write("extern const lv_image_dsc_t xiaorui_blink_%s;\n" % nm)
with open(OUTC, "w") as f:
    f.write("// 由 tools/gen_procedural_eyes.py 生成，勿手改\n#include \"xiaorui_blink_assets.h\"\n")
    for nm, m in frames:
        data = bytes(m.getdata())
        f.write("const lv_image_dsc_t xiaorui_blink_%s = {\n" % nm)
        f.write("    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_A8, .flags = 0, .w = 120, .h = 120, .stride = 120 },\n")
        f.write("    .data_size = %d,\n    .data = (const uint8_t[]){" % len(data))
        f.write(",".join(str(b) for b in data))
        f.write("},\n};\n")
print("procedural eyes done:", len(NAMES), "gifs + 4 A8")

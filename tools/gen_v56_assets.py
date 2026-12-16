#!/usr/bin/env python3
# v56 素材生成器：原生 240x120，运行时零缩放。
#   python3 gen_v56_assets.py square  → 方块版：程序化宽圆角方块 GIF + 睁眼 A8
#   python3 gen_v56_assets.py echo    → 萌眼版：EchoEar 21 GIF 洗白（保留 31 帧结构）+ 睁眼 A8
# 同时写 main/display/xiaorui_eye_style.h（XIAORUI_EYE_STYLE 1/2）。
import os, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DISP = os.path.join(ROOT, "main", "display")
GIFDIR = os.path.join(DISP, "xiaorui_gifs")
ECHO_SRC = "/home/user/fw/echo_gifs"
W, H = 240, 120

MODE = sys.argv[1] if len(sys.argv) > 1 else "square"
assert MODE in ("square", "echo")

NAMES = ["angry", "confident", "confused", "cool", "crying", "delicious", "embarrassed",
         "funny", "happy", "kissy", "laughing", "loving", "neutral", "relaxed", "sad",
         "shocked", "silly", "sleepy", "surprised", "thinking", "wakeup", "winking"]


def save_gif(path, rgba_frames, durations):
    pal = rgba_frames[0].convert("P", palette=Image.ADAPTIVE, colors=16)
    out = []
    for f in rgba_frames:
        q = f.convert("RGB").quantize(palette=pal, dither=Image.NONE)
        mask = f.split()[3].point(lambda v: 255 if v < 128 else 0)
        q.paste(255, mask)
        out.append(q)
    out[0].save(path, save_all=True, append_images=out[1:], duration=durations,
                loop=0, transparency=255, disposal=2, optimize=False)


def write_a8(name, alpha_img):
    data = bytes(alpha_img.getdata())
    with open(os.path.join(DISP, "xiaorui_blink_assets.h"), "w") as f:
        f.write("// 由 tools/gen_v56_assets.py 生成，勿手改\n#pragma once\n#include \"lvgl.h\"\n")
        f.write("extern const lv_image_dsc_t xiaorui_blink_%s;\n" % name)
    with open(os.path.join(DISP, "xiaorui_blink_assets.c"), "w") as f:
        f.write("// 由 tools/gen_v56_assets.py 生成，勿手改\n#include \"xiaorui_blink_assets.h\"\n")
        f.write("const lv_image_dsc_t xiaorui_blink_%s = {\n" % name)
        f.write("    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_A8, .flags = 0, .w = %d, .h = %d, .stride = %d },\n" % (W, H, W))
        f.write("    .data_size = %d,\n    .data = (const uint8_t[]){" % len(data))
        f.write(",".join(str(b) for b in data))
        f.write("},\n};\n")


def write_style_header(v):
    with open(os.path.join(DISP, "xiaorui_eye_style.h"), "w") as f:
        f.write("// 由 tools/gen_v56_assets.py 生成：1=方块版 2=EchoEar萌眼版\n#pragma once\n")
        f.write("#define XIAORUI_EYE_STYLE %d\n" % v)


if MODE == "square":
    EW, EH, RAD, GAP = 73, 81, 16, 15
    PAIR = EW * 2 + GAP          # 161 ≈ 67% 屏宽
    X0 = (W - PAIR) // 2         # 39
    Y0 = (H - EH) // 2           # 19
    ARC = {"happy", "laughing", "loving", "kissy", "delicious", "funny", "silly"}
    SLANT = {"angry", "cool", "confident"}
    TALL = {"shocked", "surprised", "wakeup"}
    HALF = {"sleepy", "relaxed", "thinking", "confused"}
    DROOP = {"sad", "crying", "embarrassed"}

    def draw_eye(d, x, y, w, h, r, kind, closed=False, half=False, wink=False):
        if closed or wink:
            d.rounded_rectangle([x, y + h // 2 - 5, x + w, y + h // 2 + 5], radius=4, fill=255)
            return
        if half:
            h = h // 2
            y = y + h // 2
        if kind == "arc":
            d.arc([x, y, x + w, y + h * 2], 180, 360, fill=255, width=max(10, h // 4))
            return
        if kind == "tall":
            h = int(h * 1.2); y = y - int(h * 0.1); r = int(r * 1.8)
        if kind == "slant":
            d.polygon([(x, y + 10), (x + w, y), (x + w, y + h), (x, y + h)], fill=255)
            return
        if kind == "droop":
            d.polygon([(x, y), (x + w, y + 10), (x + w, y + h), (x, y + h)], fill=255)
            return
        d.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=255)

    def frame(kind, closed=False, half=False, wink=False):
        im = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(im)
        draw_eye(d, X0, Y0, EW, EH, RAD, kind, closed, half, False)
        draw_eye(d, X0 + EW + GAP, Y0, EW, EH, RAD, kind, closed, half, wink)
        return im

    def kind_of(name):
        for k, s in (("arc", ARC), ("slant", SLANT), ("tall", TALL), ("half", HALF), ("droop", DROOP)):
            if name in s:
                return k
        return "rect"

    # v62：活跃态 GIF 放慢眨眼节奏。原来 20 帧经 Pillow 合并后只剩 5 帧、整循环 0.89s，
    # 每 0.9s 眨一次且半闭/全闭只有 70ms，30fps 刷新下会闪横线+卡顿。
    # 现在：睁眼 60 帧(合并 2400ms) + 半闭 90ms + 全闭 110ms + 半闭 90ms + 睁眼 10 帧(400ms)，
    # 换循环后睁眼实际约 2.8s，一次眨眼 ~3.1s 周期。
    seq = ["open"] * 60 + ["half", "closed", "half"] + ["open"] * 10
    seq_dur = {"open": 40, "half": 60, "closed": 70}  # v63: 眨眼三帧 190ms，快一点不拖
    for name in NAMES:
        kind = kind_of(name)
        masks, durs = [], []
        for i, st in enumerate(seq):
            closed = (st == "closed")
            half = (st == "half")
            wink = (name == "winking" and i >= 4)
            m = frame(kind, closed, half, wink)
            col = Image.new("RGBA", (W, H), (255, 255, 255, 0))
            col.putalpha(m)
            masks.append(col)
            durs.append(seq_dur[st])
        save_gif(os.path.join(GIFDIR, name + ".gif"), masks, durs)
    write_a8("open", frame("rect"))
    write_style_header(1)
    print("v56 square done: 22 gifs + open A8, canvas", W, H, "pair", PAIR)

else:
    # EchoEar 抠图 → 情绪映射（21 素材覆盖 22 名，angry/cool 共用斜眼）
    MAP = {
        "neutral": "0068323f", "happy": "0066f926", "laughing": "0068bbf4",
        "funny": "00695820", "sad": "00660520", "angry": "00647504",
        "cool": "00647504", "crying": "0065b173", "loving": "0067e082",
        "embarrassed": "0066565f", "surprised": "006790cb", "shocked": "00690488",
        "thinking": "006a408f", "winking": "006a920d", "relaxed": "00687db0",
        "confused": "00650f8e", "delicious": "00656262", "kissy": "00674269",
        "confident": "0064c0b8", "sleepy": "0069a539", "silly": "0066ab51",
        "wakeup": "0069e894",
    }

    def whiten_frames(src):
        from PIL import ImageChops
        im = Image.open(src)
        frames, durs = [], []
        try:
            while True:
                durs.append(im.info.get("duration", 100))
                f = im.convert("RGBA")
                bg = Image.new("RGBA", f.size, (0, 0, 0, 255))
                bg.alpha_composite(f)
                r, g, b, _ = bg.split()
                a = ImageChops.lighter(ImageChops.lighter(r, g), b)  # 青主体→255，黑底→0，边缘半透明
                out = Image.new("RGBA", f.size, (255, 255, 255, 0))
                out.putalpha(a)
                frames.append(out)
                im.seek(im.tell() + 1)
        except EOFError:
            pass
        return frames, durs

    neutral_alpha = None
    for name in NAMES:
        src = os.path.join(ECHO_SRC, "EchoEar.bin_%s.gif" % MAP[name])
        frames, durs = whiten_frames(src)
        assert len(frames) >= 20, (name, len(frames))
        save_gif(os.path.join(GIFDIR, name + ".gif"), frames, durs)
        if name == "neutral":
            neutral_alpha = frames[0].split()[3]
        print("echo", name, "<-", MAP[name], len(frames), "frames")
    write_a8("open", neutral_alpha)
    write_style_header(2)
    print("v56 echo done: 22 gifs (31f/100ms) + open A8")
#!/usr/bin/env python3
# v55 素材管线：
#  1) 22 张 GIF 去掉灰环 + 右下白点，只留眼睛/情绪笔画，保持 120 画布与帧时序（运行时再放大）
#  2) 从 neutral 抽 睁/半/闭/半 四帧生成 A8 静态眨眼帧（flash 常驻，待机用，作者同款稳定路径）
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GIFDIR = os.path.join(ROOT, "main", "display", "xiaorui_gifs")
OUTC = os.path.join(ROOT, "main", "display", "xiaorui_blink_assets.c")
OUTH = os.path.join(ROOT, "main", "display", "xiaorui_blink_assets.h")


def is_ring(r, g, b):
    return abs(r - g) < 14 and abs(g - b) < 14 and 30 < r < 170


def is_dot(x, y, r, g, b):
    # 右下状态点整块区域抹掉（含抗锯齿边缘）
    return x > 70 and y > 85


def clean_frame(im):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            if is_ring(r, g, b) or is_dot(x, y, r, g, b):
                px[x, y] = (0, 0, 0, 0)
    return im


def process_gifs():
    for fn in sorted(os.listdir(GIFDIR)):
        if not fn.endswith(".gif"):
            continue
        path = os.path.join(GIFDIR, fn)
        src = Image.open(path)
        frames, durations = [], []
        n = getattr(src, "n_frames", 1)
        for i in range(n):
            src.seek(i)
            durations.append(src.info.get("duration", 40))
            frames.append(clean_frame(src))
        # 重新编码：自适应调色板 + 透明
        pal = frames[0].convert("P", palette=Image.ADAPTIVE, colors=64)
        out = []
        for f in frames:
            q = f.convert("RGB").quantize(palette=pal, dither=Image.NONE)
            # 透明掩码
            mask = f.split()[3].point(lambda a: 255 if a < 128 else 0)
            q.paste(255, mask)  # index255 作透明
            out.append(q)
        palinfo = pal.getpalette()
        out[0].save(path, save_all=True, append_images=out[1:], duration=durations,
                    loop=0, transparency=255, disposal=2, optimize=False)
    print("gifs cleaned:", len(os.listdir(GIFDIR)))


def a8_frame(im):
    g = im.convert("L")
    return bytes(g.getdata())


def gen_blink():
    src = Image.open(os.path.join(GIFDIR, "neutral.gif"))
    names = ["open", "half", "closed", "half2"]
    datas = []
    for i, nm in enumerate(names):
        src.seek(i)
        datas.append((nm, a8_frame(clean_frame(src))))
    with open(OUTH, "w") as f:
        f.write("// 由 tools/gen_eyes_assets.py 生成，勿手改\n#pragma once\n#include \"lvgl.h\"\n")
        for nm, _ in datas:
            f.write(f"extern const lv_image_dsc_t xiaorui_blink_{nm};\n")
    with open(OUTC, "w") as f:
        f.write("// 由 tools/gen_eyes_assets.py 生成，勿手改\n#include \"xiaorui_blink_assets.h\"\n")
        for nm, data in datas:
            f.write(f"const lv_image_dsc_t xiaorui_blink_{nm} = {{\n")
            f.write("    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_A8, .flags = 0, .w = 120, .h = 120, .stride = 120 },\n")
            f.write("    .data_size = " + str(len(data)) + ",\n    .data = (const uint8_t[]){")
            f.write(",".join(str(b) for b in data))
            f.write("},\n};\n")
    print("blink assets:", [nm for nm, _ in datas])


process_gifs()
gen_blink()

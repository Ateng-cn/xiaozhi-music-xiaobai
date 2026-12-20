#!/usr/bin/env python3
"""小瑞 22 张表情 GIF：120x120 原生素材 -> 160x160（V4.2 适度表情版）.

用法:
    python3 tools/gen_xiaorui_gifs_160.py [src_dir] [out_dir]
默认 src_dir=/home/user/fw/hk/main/assets/emoji_houzzkit
默认 out_dir=<repo>/main/display/xiaorui_gifs

规则:
  - 每帧 LANCZOS 放大到 160x160，固定 8 级灰度调色板（0..255 等距），纯黑不透明底；
  - 保留每帧 duration（40ms），Pillow 会把连续相同帧合并并把时长累加，动画总时长不变；
  - optimize=True + disposal=2，22 张合计约 1.25 MB（原 120x120 版 2.37 MB，反而更小）。
屏幕布局对应：容器 240x160（屏幕 y=40..200），GIF 居中（对象 x=40,y=0），
不裁边；亮部约 y=45..195，不碰顶栏（0..24）和底部状态字（约 y=202..226）。
"""
import glob
import os
import sys

import numpy as np
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SRC = '/home/user/fw/hk/main/assets/emoji_houzzkit'
DEFAULT_OUT = os.path.join(REPO, 'main', 'display', 'xiaorui_gifs')

SIZE = 160
LEVELS = np.round(np.linspace(0, 255, 8)).astype(np.uint8)  # 0,36,73,109,146,182,219,255
PALETTE = [int(v) for v in LEVELS for _ in range(3)]


def convert(src_path, out_path):
    im = Image.open(src_path)
    frames, durations = [], []
    for i in range(im.n_frames):
        im.seek(i)
        durations.append(im.info.get('duration', 40))
        gray = im.convert('L').resize((SIZE, SIZE), Image.LANCZOS)
        arr = np.asarray(gray).astype(np.int16)
        idx = np.abs(arr[:, :, None] - LEVELS.astype(np.int16)[None, None, :]).argmin(axis=2).astype(np.uint8)
        fr = Image.fromarray(idx, 'P')
        fr.putpalette(PALETTE)
        frames.append(fr)
    frames[0].save(out_path, save_all=True, append_images=frames[1:], duration=durations,
                   loop=0, optimize=True, disposal=2)
    # 校验：总时长与首帧尺寸
    out = Image.open(out_path)
    total = 0
    for i in range(out.n_frames):
        out.seek(i)
        total += out.info.get('duration', 0)
    assert out.size == (SIZE, SIZE), out.size
    assert total == sum(durations), (total, sum(durations))
    return os.path.getsize(out_path)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SRC
    out = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_OUT
    os.makedirs(out, exist_ok=True)
    total = 0
    files = sorted(glob.glob(os.path.join(src, '*.gif')))
    for p in files:
        name = os.path.basename(p)
        sz = convert(p, os.path.join(out, name))
        total += sz
        print(f'{name:16s} {sz:7d} B')
    print(f'{len(files)} files, total {total} B ({total / 1048576:.2f} MB)')


if __name__ == '__main__':
    main()
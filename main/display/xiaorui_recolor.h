#pragma once

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

// 把一张 GIF 原样拷到 dst，并把调色板里的「无彩色条目」（灰阶，含纯白眼睛、
// 抗锯齿灰边、灰环）按亮度比例染成目标色：new = target * v / 255。
// 纯黑仍是黑，彩色条目（如果有）一律不动。帧数据、时序、形状零改动。
// 只解析 GIF 块结构定位全局/局部颜色表，绝不盲扫字节，不会误伤压缩数据。
// 成功返回写入字节数（等于 src_len），失败返回 0（dst 内容不可用）。
size_t xiaorui_gif_recolor(const uint8_t* src, size_t src_len,
                           uint8_t* dst, size_t dst_cap,
                           uint8_t r, uint8_t g, uint8_t b);

#ifdef __cplusplus
}
#endif
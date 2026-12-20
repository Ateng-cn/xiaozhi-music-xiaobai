#pragma once

#include "lvgl.h"

#define XIAORUI_FACE_W 240
#define XIAORUI_FACE_H 160

// 小瑞原生表情 GIF（22 张，由 120×120 原生素材 Lanczos 放大到 160×160 重编码，40ms/帧循环，白眼睛黑底，原样嵌入不重采样）
// 用法：lv_gif_set_src(obj, xiaorui_gif_dsc_colored("happy", eye_rgb));

#ifdef __cplusplus
extern "C" {
#endif

typedef struct {
    const char* name;
    const lv_image_dsc_t* img;
} xiaorui_gif_entry;

extern const xiaorui_gif_entry xiaorui_gif_table[];
extern const int xiaorui_gif_count;

// 找不到就返回 neutral（白色原版，数据在 flash）
const lv_image_dsc_t* xiaorui_gif_dsc(const char* name);

// 带眼睛颜色的取图：rgb=0xFFFFFF 直接返回 flash 原版（零拷贝）；
// 其它颜色把 GIF 拷到 PSRAM scratch 缓冲改调色板后返回（两块缓冲交替，
// 保证换色时指针变化、lv_gif 重启播放，且上一张的数据在被替换前一直有效）。
// PSRAM 分配失败时退回白色原版。只在 display 锁内调用。
const lv_image_dsc_t* xiaorui_gif_dsc_colored(const char* name, uint32_t rgb);

#ifdef __cplusplus
}
#endif
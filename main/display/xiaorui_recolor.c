// 小瑞 GIF 运行时换色：只动颜色表，不碰帧数据。
// 纯 C、无平台依赖，可在宿主机上单测（见 /home/user/fw/eafdec 同级的测试脚本）。
#include "xiaorui_recolor.h"

#include <string.h>

// 无彩色判定容差：R/G/B 极差 <= 16 视为灰阶（白眼睛、抗锯齿灰边、灰环都在此列）。
// 染色按亮度等比：new = target * v / 255，黑仍是黑，白变成目标色，
// 中间的抗锯齿灰边变成目标色的暗版，边缘过渡原样保留。
#define ACHROMA_TOL 16

static void tint_table(uint8_t* p, size_t entries, uint8_t r, uint8_t g, uint8_t b)
{
    for (size_t i = 0; i < entries; i++) {
        uint8_t rr = p[0], gg = p[1], bb = p[2];
        uint8_t mx = rr > gg ? (rr > bb ? rr : bb) : (gg > bb ? gg : bb);
        uint8_t mn = rr < gg ? (rr < bb ? rr : bb) : (gg < bb ? gg : bb);
        if ((int)mx - (int)mn <= ACHROMA_TOL) {
            p[0] = (uint8_t)(((uint32_t)r * mx + 127) / 255);
            p[1] = (uint8_t)(((uint32_t)g * mx + 127) / 255);
            p[2] = (uint8_t)(((uint32_t)b * mx + 127) / 255);
        }
        p += 3;
    }
}

size_t xiaorui_gif_recolor(const uint8_t* src, size_t src_len,
                           uint8_t* dst, size_t dst_cap,
                           uint8_t r, uint8_t g, uint8_t b)
{
    if (src == NULL || dst == NULL || src_len < 13 || dst_cap < src_len) {
        return 0;
    }
    if (memcmp(src, "GIF89a", 6) != 0 && memcmp(src, "GIF87a", 6) != 0) {
        return 0;
    }
    memcpy(dst, src, src_len);

    size_t pos = 6;
    // 逻辑屏幕描述符 7 字节
    uint8_t packed = dst[pos + 4];
    pos += 7;
    if (packed & 0x80) {
        size_t entries = (size_t)1 << ((packed & 7) + 1);
        size_t bytes = entries * 3;
        if (pos + bytes > src_len) {
            return 0;
        }
        tint_table(dst + pos, entries, r, g, b);
        pos += bytes;
    }

    while (pos < src_len) {
        uint8_t intro = dst[pos++];
        if (intro == 0x3B) {  // trailer
            return src_len;
        }
        if (intro == 0x21) {  // 扩展块：标签 + 若干子块
            if (pos >= src_len) {
                return 0;
            }
            uint8_t label = dst[pos++];
            if (label == 0x01) {  // 纯文本扩展：固定 12 字节头
                pos += 12;
                if (pos > src_len) {
                    return 0;
                }
            }
            // 子块串：长度字节 + 数据，0 结束（GCE/应用/注释/纯文本通用）
            while (pos < src_len) {
                uint8_t n = dst[pos++];
                if (n == 0) {
                    break;
                }
                pos += n;
                if (pos > src_len) {
                    return 0;
                }
            }
            continue;
        }
        if (intro == 0x2C) {  // 图像描述符：引导符后还有 9 字节（left2 top2 w2 h2 packed1）
            if (pos + 9 > src_len) {
                return 0;
            }
            uint8_t ipacked = dst[pos + 8];
            pos += 9;
            if (ipacked & 0x80) {
                size_t entries = (size_t)1 << ((ipacked & 7) + 1);
                size_t bytes = entries * 3;
                if (pos + bytes > src_len) {
                    return 0;
                }
                tint_table(dst + pos, entries, r, g, b);
                pos += bytes;
            }
            // LZW 最小码长字节 + 图像数据子块串（只跳过，不解析内容）
            if (pos >= src_len) {
                return 0;
            }
            pos += 1;
            while (pos < src_len) {
                uint8_t n = dst[pos++];
                if (n == 0) {
                    break;
                }
                pos += n;
                if (pos > src_len) {
                    return 0;
                }
            }
            continue;
        }
        return 0;  // 未知块：结构对不上，放弃换色
    }
    return 0;  // 没走到 trailer
}
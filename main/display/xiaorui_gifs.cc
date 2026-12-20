#include "xiaorui_gifs.h"

#include <cstring>
#include <esp_log.h>

extern const uint8_t _binary_angry_gif_start[];
extern const uint8_t _binary_angry_gif_end[];
extern const uint8_t _binary_confident_gif_start[];
extern const uint8_t _binary_confident_gif_end[];
extern const uint8_t _binary_confused_gif_start[];
extern const uint8_t _binary_confused_gif_end[];
extern const uint8_t _binary_cool_gif_start[];
extern const uint8_t _binary_cool_gif_end[];
extern const uint8_t _binary_crying_gif_start[];
extern const uint8_t _binary_crying_gif_end[];
extern const uint8_t _binary_delicious_gif_start[];
extern const uint8_t _binary_delicious_gif_end[];
extern const uint8_t _binary_embarrassed_gif_start[];
extern const uint8_t _binary_embarrassed_gif_end[];
extern const uint8_t _binary_funny_gif_start[];
extern const uint8_t _binary_funny_gif_end[];
extern const uint8_t _binary_happy_gif_start[];
extern const uint8_t _binary_happy_gif_end[];
extern const uint8_t _binary_kissy_gif_start[];
extern const uint8_t _binary_kissy_gif_end[];
extern const uint8_t _binary_laughing_gif_start[];
extern const uint8_t _binary_laughing_gif_end[];
extern const uint8_t _binary_loving_gif_start[];
extern const uint8_t _binary_loving_gif_end[];
extern const uint8_t _binary_neutral_gif_start[];
extern const uint8_t _binary_neutral_gif_end[];
extern const uint8_t _binary_relaxed_gif_start[];
extern const uint8_t _binary_relaxed_gif_end[];
extern const uint8_t _binary_sad_gif_start[];
extern const uint8_t _binary_sad_gif_end[];
extern const uint8_t _binary_shocked_gif_start[];
extern const uint8_t _binary_shocked_gif_end[];
extern const uint8_t _binary_silly_gif_start[];
extern const uint8_t _binary_silly_gif_end[];
extern const uint8_t _binary_sleepy_gif_start[];
extern const uint8_t _binary_sleepy_gif_end[];
extern const uint8_t _binary_surprised_gif_start[];
extern const uint8_t _binary_surprised_gif_end[];
extern const uint8_t _binary_thinking_gif_start[];
extern const uint8_t _binary_thinking_gif_end[];
extern const uint8_t _binary_wakeup_gif_start[];
extern const uint8_t _binary_wakeup_gif_end[];
extern const uint8_t _binary_winking_gif_start[];
extern const uint8_t _binary_winking_gif_end[];

static lv_image_dsc_t dsc_angry = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_confident = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_confused = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_cool = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_crying = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_delicious = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_embarrassed = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_funny = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_happy = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_kissy = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_laughing = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_loving = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_neutral = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_relaxed = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_sad = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_shocked = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_silly = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_sleepy = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_surprised = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_thinking = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_wakeup = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};
static lv_image_dsc_t dsc_winking = {
    .header = { .magic = LV_IMAGE_HEADER_MAGIC, .cf = LV_COLOR_FORMAT_RAW, .flags = 0, .w = 160, .h = 160 },
    .data_size = 0,
    .data = nullptr,
};

const xiaorui_gif_entry xiaorui_gif_table[] = {
    {"angry", &dsc_angry},
    {"confident", &dsc_confident},
    {"confused", &dsc_confused},
    {"cool", &dsc_cool},
    {"crying", &dsc_crying},
    {"delicious", &dsc_delicious},
    {"embarrassed", &dsc_embarrassed},
    {"funny", &dsc_funny},
    {"happy", &dsc_happy},
    {"kissy", &dsc_kissy},
    {"laughing", &dsc_laughing},
    {"loving", &dsc_loving},
    {"neutral", &dsc_neutral},
    {"relaxed", &dsc_relaxed},
    {"sad", &dsc_sad},
    {"shocked", &dsc_shocked},
    {"silly", &dsc_silly},
    {"sleepy", &dsc_sleepy},
    {"surprised", &dsc_surprised},
    {"thinking", &dsc_thinking},
    {"wakeup", &dsc_wakeup},
    {"winking", &dsc_winking},
};
const int xiaorui_gif_count = 22;

// 表的地址在链接期才知道，构造函数里补指针和大小
__attribute__((constructor)) static void InitXiaoruiGifs(void)
{
    dsc_angry.data = _binary_angry_gif_start;
    dsc_angry.data_size = (size_t)(_binary_angry_gif_end - _binary_angry_gif_start);
    dsc_confident.data = _binary_confident_gif_start;
    dsc_confident.data_size = (size_t)(_binary_confident_gif_end - _binary_confident_gif_start);
    dsc_confused.data = _binary_confused_gif_start;
    dsc_confused.data_size = (size_t)(_binary_confused_gif_end - _binary_confused_gif_start);
    dsc_cool.data = _binary_cool_gif_start;
    dsc_cool.data_size = (size_t)(_binary_cool_gif_end - _binary_cool_gif_start);
    dsc_crying.data = _binary_crying_gif_start;
    dsc_crying.data_size = (size_t)(_binary_crying_gif_end - _binary_crying_gif_start);
    dsc_delicious.data = _binary_delicious_gif_start;
    dsc_delicious.data_size = (size_t)(_binary_delicious_gif_end - _binary_delicious_gif_start);
    dsc_embarrassed.data = _binary_embarrassed_gif_start;
    dsc_embarrassed.data_size = (size_t)(_binary_embarrassed_gif_end - _binary_embarrassed_gif_start);
    dsc_funny.data = _binary_funny_gif_start;
    dsc_funny.data_size = (size_t)(_binary_funny_gif_end - _binary_funny_gif_start);
    dsc_happy.data = _binary_happy_gif_start;
    dsc_happy.data_size = (size_t)(_binary_happy_gif_end - _binary_happy_gif_start);
    dsc_kissy.data = _binary_kissy_gif_start;
    dsc_kissy.data_size = (size_t)(_binary_kissy_gif_end - _binary_kissy_gif_start);
    dsc_laughing.data = _binary_laughing_gif_start;
    dsc_laughing.data_size = (size_t)(_binary_laughing_gif_end - _binary_laughing_gif_start);
    dsc_loving.data = _binary_loving_gif_start;
    dsc_loving.data_size = (size_t)(_binary_loving_gif_end - _binary_loving_gif_start);
    dsc_neutral.data = _binary_neutral_gif_start;
    dsc_neutral.data_size = (size_t)(_binary_neutral_gif_end - _binary_neutral_gif_start);
    dsc_relaxed.data = _binary_relaxed_gif_start;
    dsc_relaxed.data_size = (size_t)(_binary_relaxed_gif_end - _binary_relaxed_gif_start);
    dsc_sad.data = _binary_sad_gif_start;
    dsc_sad.data_size = (size_t)(_binary_sad_gif_end - _binary_sad_gif_start);
    dsc_shocked.data = _binary_shocked_gif_start;
    dsc_shocked.data_size = (size_t)(_binary_shocked_gif_end - _binary_shocked_gif_start);
    dsc_silly.data = _binary_silly_gif_start;
    dsc_silly.data_size = (size_t)(_binary_silly_gif_end - _binary_silly_gif_start);
    dsc_sleepy.data = _binary_sleepy_gif_start;
    dsc_sleepy.data_size = (size_t)(_binary_sleepy_gif_end - _binary_sleepy_gif_start);
    dsc_surprised.data = _binary_surprised_gif_start;
    dsc_surprised.data_size = (size_t)(_binary_surprised_gif_end - _binary_surprised_gif_start);
    dsc_thinking.data = _binary_thinking_gif_start;
    dsc_thinking.data_size = (size_t)(_binary_thinking_gif_end - _binary_thinking_gif_start);
    dsc_wakeup.data = _binary_wakeup_gif_start;
    dsc_wakeup.data_size = (size_t)(_binary_wakeup_gif_end - _binary_wakeup_gif_start);
    dsc_winking.data = _binary_winking_gif_start;
    dsc_winking.data_size = (size_t)(_binary_winking_gif_end - _binary_winking_gif_start);
}

const lv_image_dsc_t* xiaorui_gif_dsc(const char* name)
{
    if (name == nullptr) {
        return &dsc_neutral;
    }
    for (int i = 0; i < xiaorui_gif_count; i++) {
        if (strcmp(xiaorui_gif_table[i].name, name) == 0) {
            return xiaorui_gif_table[i].img;
        }
    }
    return &dsc_neutral;
}

// 保留接口兼容；新表情为原始黑白 GIF，不做旧调色板换色。
const lv_image_dsc_t* xiaorui_gif_dsc_colored(const char* name, uint32_t rgb)
{
    (void)rgb;
    return xiaorui_gif_dsc(name);
}

#ifndef SETTINGS_H
#define SETTINGS_H

#include <functional>
#include <string>
#include <nvs_flash.h>

// 写 NVS 会短暂关掉 flash cache，IDF 会断言当前任务的栈必须在内部 RAM。
// 栈在 PSRAM 的任务（音乐播放、网络收发、MCP 回调）直接写会 abort 整机重启
// （watch3.log:3914 assert esp_task_stack_is_sane_cache_disabled）。
// 所以所有写路径都必须经过它：自己栈不安全就切到专用 worker 上写。
void RunNvsWrite(const std::function<void()>& fn);

// v56 萌眼版：GIF 全天解码（PSRAM）撞上 flash 写关缓存会双核 panic。
// 显示层注册这对闸门后，RunNvsWrite 在真正写之前先停 GIF 解码、写完恢复。
// 回调可能来自任意任务（含 LVGL 任务自身），实现里用可重入的显示锁。
using FlashGateFn = void (*)();
void SetFlashWriteGate(FlashGateFn pause, FlashGateFn resume);

class Settings {
public:
    Settings(const std::string& ns, bool read_write = false);
    ~Settings();

    std::string GetString(const std::string& key, const std::string& default_value = "");
    void SetString(const std::string& key, const std::string& value);
    int32_t GetInt(const std::string& key, int32_t default_value = 0);
    void SetInt(const std::string& key, int32_t value);
    void EraseKey(const std::string& key);
    void EraseAll();

private:
    std::string ns_;
    nvs_handle_t nvs_handle_ = 0;
    bool read_write_ = false;
    bool dirty_ = false;
};

#endif

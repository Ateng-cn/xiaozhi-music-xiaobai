# 小白定制版固件（xiaozhi-music-xiaobai）

**小智音乐版 · 小白显示形态改造**

本仓库是面向 **星智 Cube 1.54 (WiFi)**（`xingzhi-cube-1.54tft-wifi`，ESP32-S3-N16R8，240×240 TFT）的定制固件存档，基于上游 [geek-alpha/xiaozhi-esp32-music](https://github.com/geek-alpha/xiaozhi-esp32-music)（上游提交 `6003544`）二次开发，保留原项目 MIT 许可证。

发布版本：**v1.0.1**（固件内部版本沿用上游基线 `2.0.39`，OTA 已关闭）。

## 主要功能

- **小白显示形态**：待机大眼 + 顶栏状态显示；待机表情 GIF 放大到 160×160（面部容器 240×160 居中），底部状态文字完整显示；联网启动不再弹出通知字样。
- **待机表情循环**：启动先显示 `neutral` 首帧静帧，联网进入待机后循环播放 `neutral.gif`（每轮之间随机停顿 1.2–2.8 s）。
- **22 张原始彩色表情 GIF**：待命、聆听、说话使用完整表情映射；聆听使用 `wakeup`，回答优先使用服务端下发的 `llm.emotion`，缺省回落 `neutral`。
- **表情模式 / 文字聊天模式**：默认表情模式、无字幕；通过 `self.screen.set_chat_mode` 切换文字聊天并显示字幕，返回待机后自动切回表情模式。
- **五色界面配色**：待机大眼、顶栏、底部状态文字支持白 / 淡蓝 / 青 / 绿 / 琥珀，并支持 `#RRGGBB` 自定义；通过 `self.screen.set_ui_color` 设置。表情 GIF 不参与染色。
- **Wi-Fi HT20 固定**：在 `esp_wifi_start()` 之前强制 STA 带宽为 HT20，降低 2.4G 拥挤环境干扰；由 `tools/patch_wifi_ht20.py` 固化，组件重装后需重新执行。
- **OTA 关闭**：`CONFIG_OTA_URL=""`，开机跳过固件版本检查，不访问远端 OTA 清单，界面无更新警告；`tools/sync_ota_url.py` 在构建前也会强制保持为空。
- **音乐与电台**：保留上游音乐播放、队列、电台浏览与播放能力；音乐自然播放完毕返回待机。
- **提醒与天气**：保留上游闹钟提醒与天气查询能力。

## 内置 MCP 工具（21 个）

- 设备与屏幕：`self.get_device_status`、`self.audio_speaker.set_volume`、`self.screen.set_brightness`、`self.screen.set_chat_mode`、`self.screen.set_ui_color`
- 摄像头：`self.camera.take_photo`
- 音乐：`self.music.play_song`、`self.music.play_queue`、`self.music.browse_radio`、`self.music.play_radio`、`self.music.stop`、`self.music.set_display_mode`
- 闹钟：`self.alarm.set`、`self.alarm.list`、`self.alarm.cancel`、`self.alarm.ring`
- 天气：`self.weather.set_city`、`self.weather.auto`、`self.weather.get`
- 电源：`self.system.set_power_save`、`self.system.get_power_save`

## 编译环境

- ESP-IDF **v5.4**
- 目标芯片：**esp32s3**
- 开发板配置：`CONFIG_BOARD_TYPE_XINGZHI_Cube_1_54TFT_WIFI=y`
- 分区表：`partitions/v1/16m.csv`（16MB Flash）

`sdkconfig`、`dependencies.lock`、`managed_components/` 不入库，由默认配置和组件管理器生成。

## 编译步骤

首次编译（Windows，ESP-IDF 5.4 CMD）：

```bat
idf.py set-target esp32s3
python tools\sync_ota_url.py
python tools\patch_wifi_ht20.py
idf.py build
```

Linux / macOS：

```bash
export SDKCONFIG_DEFAULTS="sdkconfig.defaults;sdkconfig.defaults.esp32s3;sdkconfig.xz-music.defaults"
idf.py set-target esp32s3
python tools/sync_ota_url.py
# 若 managed_components 尚未生成，先执行一次 idf.py reconfigure 拉取组件
python tools/patch_wifi_ht20.py
idf.py build
```

Windows 下也可直接运行一键脚本（会自动检查配置、保持 OTA 为空并应用 HT20 补丁）：

```bat
build_xz.cmd            :: 只编译
build_xz.cmd COM3       :: 编译 + 烧写到 COM3 + 打开串口监视
```

> 说明：`tools/patch_wifi_ht20.py` 修改的是 `managed_components/78__esp-wifi-connect/wifi_station.cc`。更换电脑或删除 `managed_components/` 后需要重新执行；可用 `python tools/patch_wifi_ht20.py --check` 检查状态。

## 烧写

仅烧写 app 分区，保留设备 NVS（配网信息等）：

```bash
idf.py -p COM5 app-flash monitor
```

或直接烧写 Release 提供的 app 镜像到 `0x100000`：

```bash
esptool.py --chip esp32s3 --port COM5 --baud 460800 write_flash 0x100000 xiaobai-v1.0.1-app@0x100000.bin
```

> 不要整片烧写 `0x0`，否则会清除设备 NVS 配网信息。

## 版本与发布

- Release 标签：`v1.0.1`
- Release 附件：`xiaobai-v1.0.1-app@0x100000.bin`
- 固件内部版本：沿用上游基线 `2.0.39`；OTA 已关闭

## 上游来源与许可

- 上游项目：`https://github.com/geek-alpha/xiaozhi-esp32-music`
- 上游基线提交：`6003544`
- 许可证：MIT（见 [LICENSE](LICENSE)）

本仓库仅保留小白定制版发布所需源码与资源，不包含上游历史中的调试日志、凭据文件与旧 OTA 固件包。
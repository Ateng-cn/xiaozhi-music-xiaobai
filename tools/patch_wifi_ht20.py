# -*- coding: utf-8 -*-
"""把 STA 带宽固定在 HT20，减少 2.4G 拥挤环境下的干扰与重传。

关键点：esp_wifi_set_bandwidth(WIFI_IF_STA, WIFI_BW_HT20) 必须在 esp_wifi_start()
之前调用。在启动后或已连接状态下调用会把 STA 踢回 init（实测会导致扫描瞬时空返回、
连上-踢断死循环），所以不能放在 wifi_board.cc 里，只能改组件内部的启动顺序。

managed_components/ 在 .gitignore 里，组件重装或换机器时会丢，故固化成脚本。

用法:
  python tools/patch_wifi_ht20.py           # 打补丁（已打过就跳过）
  python tools/patch_wifi_ht20.py --check   # 只看状态，不动文件
  python tools/patch_wifi_ht20.py --revert  # 还原为上游顺序（不强制 HT20）
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TARGET = os.path.join(ROOT, "managed_components", "78__esp-wifi-connect", "wifi_station.cc")

MARKER = "Force HT20 before start"

OLD = """    ESP_ERROR_CHECK(esp_wifi_init(&cfg));
    ESP_ERROR_CHECK(esp_wifi_set_mode(WIFI_MODE_STA));
    ESP_ERROR_CHECK(esp_wifi_start());"""

NEW = """    ESP_ERROR_CHECK(esp_wifi_init(&cfg));
    ESP_ERROR_CHECK(esp_wifi_set_mode(WIFI_MODE_STA));
    // 2026-12-16：HT20 必须在 esp_wifi_start() 之前设置；start 之后或已连接时再调会重启/踢断 STA。
    // managed_components 不入库，由 tools/patch_wifi_ht20.py 固化。
    esp_err_t bw_err = esp_wifi_set_bandwidth(WIFI_IF_STA, WIFI_BW_HT20);
    ESP_LOGI(TAG, "Force HT20 before start: %s", esp_err_to_name(bw_err));
    ESP_ERROR_CHECK(esp_wifi_start());"""


def read():
    with open(TARGET, encoding="utf-8") as fp:
        return fp.read()


def write(text):
    with open(TARGET, "w", encoding="utf-8", newline="") as fp:
        fp.write(text)


def state(text):
    if MARKER in text:
        return "patched"
    if OLD in text:
        return "clean"
    return "unknown"


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode not in ("", "--check", "--revert"):
        print("用法: patch_wifi_ht20.py [--check|--revert]")
        return 2

    if not os.path.exists(TARGET):
        print(f"找不到 {TARGET}")
        print("请先运行 idf.py set-target esp32s3 或 idf.py reconfigure 下载 managed_components。")
        return 1

    text = read()
    cur = state(text)
    print(f"state: {cur}")

    if mode == "--check":
        return 0 if cur != "unknown" else 1

    if mode == "--revert":
        if cur == "clean":
            print("无需还原")
            return 0
        if MARKER not in text:
            print("未知状态，未改动")
            return 1
        write(text.replace(NEW, OLD, 1))
        print("已还原为不强制 HT20")
        return 0

    if cur == "patched":
        print("已经是 HT20 补丁，跳过")
        return 0
    if cur == "unknown":
        print("找不到期望的启动顺序，未改动")
        return 1
    write(text.replace(OLD, NEW, 1))
    print("已打入 HT20 补丁（start 之前设置）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
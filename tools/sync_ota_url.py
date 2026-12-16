"""本仓库关闭 OTA：构建前确保 sdkconfig 中的 CONFIG_OTA_URL 保持为空。

sdkconfig 在 .gitignore 里，不会随仓库分发；如果本机之前被其他分支或上游
脚本写入过 OTA 地址，编译出来的固件就会去拉上游清单。这里统一改回空值，
让本仓库所有分支构建出的固件都跳过 OTA 版本检查。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    cfg = ROOT / "sdkconfig"
    if not cfg.exists():
        print("[ota-url] sdkconfig 不存在，跳过（Kconfig 默认 CONFIG_OTA_URL 为空）")
        return 0

    with open(cfg, "r", encoding="utf-8", newline="") as f:
        text = f.read()

    new, hits = re.subn(r"^CONFIG_OTA_URL=[^\r\n]*", 'CONFIG_OTA_URL=""', text, flags=re.M)
    if hits != 1:
        print(f"[ota-url] 未找到 CONFIG_OTA_URL 配置行（命中 {hits} 行），保持原样")
        return 0
    if new == text:
        print("[ota-url] CONFIG_OTA_URL 已为空")
        return 0

    with open(cfg, "w", encoding="utf-8", newline="") as f:
        f.write(new)
    print('[ota-url] 已清空 CONFIG_OTA_URL（本仓库关闭 OTA）')
    return 0


if __name__ == "__main__":
    sys.exit(main())
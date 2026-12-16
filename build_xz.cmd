@echo off
setlocal
cd /d "%~dp0"

rem One-click build/flash for Xingzhi Cube 1.54 (WiFi), board xingzhi-cube-1.54tft-wifi
rem usage: build_xz.cmd           -> build only
rem        build_xz.cmd COM3      -> build, then flash and open serial monitor

set SDKCONFIG_DEFAULTS=sdkconfig.defaults;sdkconfig.defaults.esp32s3;sdkconfig.xz-music.defaults

where idf.py >nul 2>&1
if errorlevel 1 (
    echo [x] No ESP-IDF in this window.
    echo     Open "ESP-IDF 5.4 CMD" from the Start menu, then run this script inside it.
    exit /b 1
)

if not exist sdkconfig (
    echo [1/4] First-time config: target=esp32s3, board=xingzhi-cube-1.54tft-wifi
    idf.py set-target esp32s3 || exit /b 1
)

if not exist managed_components\78__esp-wifi-connect\wifi_station.cc (
    echo [1/4] Fetch managed components
    idf.py reconfigure || exit /b 1
)

rem 本仓库关闭 OTA：确保 sdkconfig 中 CONFIG_OTA_URL 为空
echo [2/4] Keep OTA manifest URL empty
python tools\sync_ota_url.py || exit /b 1

rem managed_components 不入库，重新下载组件后需要重新固化 HT20 补丁
echo [3/4] Patch Wi-Fi HT20 before esp_wifi_start()
python tools\patch_wifi_ht20.py || exit /b 1

echo [4/4] Build
idf.py build || exit /b 1

if "%~1"=="" (
    echo.
    echo Build OK. To flash: build_xz.cmd COM3
    exit /b 0
)

echo Flash to %~1
idf.py -p %~1 app-flash monitor
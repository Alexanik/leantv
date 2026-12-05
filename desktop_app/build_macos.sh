#!/bin/bash
set -euo pipefail

cd "$(dirname "$0")"

echo "=== Сборка автономного LeanTV (CLI) для macOS ==="

export PATH="$HOME/Library/Python/3.9/bin:$HOME/Library/Python/3.10/bin:$HOME/Library/Python/3.11/bin:$HOME/Library/Python/3.12/bin:$HOME/.local/bin:$PATH"

python3 -m pip install --quiet pyinstaller --no-warn-script-location

if [ ! -f "../tv_launcher_source/lean_home.apk" ]; then
    echo "Error: LeanHome APK not found at ../tv_launcher_source/lean_home.apk."
    exit 1
fi
cp "../tv_launcher_source/lean_home.apk" "resources/lean_home.apk"

if [ -f "resources/bin/macos/adb" ]; then
    chmod +x "resources/bin/macos/adb"
fi

python3 -m PyInstaller --clean --noconfirm lean.spec

echo
echo "=== СБОРКА УСПЕШНО ЗАВЕРШЕНА! ==="
echo "Автономный исполняемый файл (ADB + APK внутри): dist/lean"
echo "Размер: $(ls -lh dist/lean | awk '{print $5}')"
echo "Для запуска выполните: ./dist/lean"
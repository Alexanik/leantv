# -*- mode: python ; coding: utf-8 -*-
import sys
import os

datas = [('resources/lean_home.apk', 'resources')]
binaries = []

adb_name = 'adb.exe' if sys.platform == "win32" else 'adb'
adb_dir = 'windows' if sys.platform == "win32" else ('macos' if sys.platform == "darwin" else 'linux')
adb_path = os.path.join('resources', 'bin', adb_dir, adb_name)
if os.path.exists(adb_path):
    binaries.append((adb_path, os.path.join('resources', 'bin', adb_dir)))

if sys.platform == "win32":
    if os.path.exists('resources/bin/windows/adb.exe'):
        binaries.append(('resources/bin/windows/AdbWinApi.dll', 'resources/bin/windows'))
        binaries.append(('resources/bin/windows/AdbWinUsbApi.dll', 'resources/bin/windows'))

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='lean',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

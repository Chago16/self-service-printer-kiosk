# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_submodules

hiddenimports = []
hiddenimports += collect_submodules('mpremote')
hiddenimports += collect_submodules('winrt.windows.devices.bluetooth.rfcomm')
hiddenimports += collect_submodules('winrt.windows.networking.sockets')
hiddenimports += collect_submodules('winrt.windows.storage.streams')
hiddenimports += [
    'serial.serialwin32',
    'serial.tools.list_ports',
    'serial.tools.list_ports_windows',
]


a = Analysis(
    ['C:/Projects/Self Service Printer Kiosk/app/main.py'],
    pathex=[],
    binaries=[],
    datas=[('C:/Projects/Self Service Printer Kiosk/app/ui', 'app/ui')],
    hiddenimports=hiddenimports,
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
    [],
    exclude_binaries=True,
    name='Kiosk',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Kiosk',
)

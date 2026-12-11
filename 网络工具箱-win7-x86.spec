# -*- mode: python ; coding: utf-8 -*-
# Win7 x86 one-file build with Universal CRT bundled (KB2999226 DLLs).
# Python 3.8/3.7 depend on UCRT, which Win7 lacks by default; these DLLs
# are placed next to python38.dll in the extraction directory.
import glob
import os

ROOT = os.path.dirname(os.path.abspath(SPEC))
UCRT = os.path.join(ROOT, 'ucrt_win7', 'x86')
ucrt_binaries = [
    (dll, '.')
    for dll in sorted(glob.glob(os.path.join(UCRT, '*.dll')))
]

a = Analysis(
    ['network_reset_gui.py'],
    pathex=[],
    binaries=ucrt_binaries,
    datas=[],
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
    name='NetworkToolbox',
    icon='icon.ico',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    version='version_info.txt',
    uac_admin=True,
)

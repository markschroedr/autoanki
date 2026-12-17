# -*- mode: python ; coding: utf-8 -*-

import os
import sys
import tomllib

with open("pyproject.toml", "rb") as project:
    version = tomllib.load(project)["project"]["version"]

icon_path = "assets/autoanki.icns" if sys.platform == "darwin" else "assets/autoanki.ico"

a = Analysis(
    ["scripts/launch_desktop.py"],
    pathex=["."],
    binaries=[],
    datas=[
        ("autoanki/system_prompt.txt", "autoanki"),
        ("autoanki/vendor/katex.min.js", "autoanki/vendor"),
        ("autoanki/vendor/KATEX_LICENSE.txt", "autoanki/vendor"),
    ],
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
    [],
    exclude_binaries=True,
    name="AutoAnki",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    icon=icon_path,
    codesign_identity=os.environ.get("AUTOANKI_SIGNING_IDENTITY"),
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="AutoAnki",
)

if sys.platform == "darwin":
    app = BUNDLE(
        coll,
        name="AutoAnki.app",
        icon=icon_path,
        bundle_identifier="com.markschroedr.autoanki",
        info_plist={
            "CFBundleDisplayName": "AutoAnki",
            "CFBundleShortVersionString": version,
            "CFBundleVersion": version,
            "NSHighResolutionCapable": True,
        },
    )

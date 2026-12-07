#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build script for NullNode NGL Spammer.
Creates a single-file executable using PyInstaller.
On Linux: produces a native ELF binary.
On Windows: produces a .exe.
"""

import os
import sys
import shutil
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIST_DIR = os.path.join(BASE_DIR, "dist")
BUILD_DIR = os.path.join(BASE_DIR, "build")


def run(cmd, **kwargs):
    print(f"\n>>> {' '.join(cmd)}")
    result = subprocess.run(cmd, **kwargs)
    if result.returncode != 0:
        print(f"FAILED: {' '.join(cmd)}")
        sys.exit(1)
    return result


def step_pyinstaller():
    """Build one-file exe."""
    for d in [DIST_DIR, BUILD_DIR]:
        if os.path.exists(d):
            shutil.rmtree(d)
    os.makedirs(DIST_DIR, exist_ok=True)

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name", "NullNodeNGL",
        "--distpath", DIST_DIR,
        "--workpath", BUILD_DIR,
        "--clean",
        "--noconfirm",
        "--paths", os.path.join(BASE_DIR, ".venv-libs"),
        "--collect-all", "yt_dlp",
        "--collect-all", "yt_dlp_ejs",
    ]

    # Include installed media tools in the standalone executable when available.
    for tool in ("ffmpeg", "ffprobe", "deno", "node"):
        location = shutil.which(tool)
        if location:
            cmd += ["--add-binary", f"{location}{os.pathsep}."]

    # Add data files
    data_files = [
        ("zvuky.mp3", "."),
    ]
    for fname, subdir in data_files:
        src = os.path.join(BASE_DIR, fname)
        if os.path.exists(src):
            if sys.platform == "win32":
                cmd += ["--add-data", f"{src};{subdir}"]
            else:
                cmd += ["--add-data", f"{src}:{subdir}"]

    # Qt plugins
    try:
        from PyQt6 import QtCore
        plugins_root = os.path.join(
            os.path.dirname(QtCore.__file__), "Qt6", "plugins"
        )
        for plugin in ["platforms", "ffmpeg", "mediaservice", "audio"]:
            pdir = os.path.join(plugins_root, plugin)
            if os.path.isdir(pdir):
                if sys.platform == "win32":
                    cmd += ["--add-data", f"{pdir};{plugin}"]
                else:
                    cmd += ["--add-data", f"{pdir}:{plugin}"]
    except Exception as e:
        print(f"  [warn] Could not locate Qt plugins: {e}")

    # Hidden imports
    hidden = [
        "httpx", "pypresence", "yt_dlp",
        
        "asyncio", "math", "json", "random", "time",
        "PyQt6", "PyQt6.QtCore", "PyQt6.QtGui",
        "PyQt6.QtWidgets", "PyQt6.QtMultimedia",
        "PyQt6.QtNetwork", "PyQt6.QtMultimediaWidgets",
    ]
    for mod in hidden:
        cmd += ["--hidden-import", mod]

    cmd.append(os.path.join(BASE_DIR, "ngl.py"))

    run(cmd)


def main():
    print("=" * 60)
    print(" NullNode NGL Spammer - Build Script (PyInstaller)")
    print("=" * 60)

    print(f"\nPlatform: {sys.platform}")
    print("This creates a single-file executable.")
    print("Note: For stronger obfuscation, build on Windows with")
    print("      a licensed PyArmor + PyInstaller setup.\n")

    print("[1/1] Building with PyInstaller...")
    step_pyinstaller()

    exe_name = "NullNodeNGL.exe" if sys.platform == "win32" else "NullNodeNGL"
    exe_path = os.path.join(DIST_DIR, exe_name)
    print("\n" + "=" * 60)
    print(f" DONE! Output: {exe_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()

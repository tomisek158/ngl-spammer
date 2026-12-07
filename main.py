"""Compatibility launcher for existing installations."""
import runpy
from pathlib import Path

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("ngl.py")), run_name="__main__")

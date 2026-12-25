#!/usr/bin/env python3
"""Synchronize blank or configured project metadata locally."""
from pathlib import Path
import subprocess
import sys
root = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, '-B', str(root/'scripts/project.py'), '--sync-only', *sys.argv[1:]], check=True)

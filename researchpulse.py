#!/usr/bin/env python3
"""
ResearchPulse-CLI — Entry Point
轻量级终端AI多源信息聚合与深度研究引擎

Usage:
    python researchpulse search <query>
    python researchpulse trending
    python researchpulse digest <topic>
    python researchpulse report <topic>
    python researchpulse config
    python researchpulse history
"""

import sys
import os

# Ensure src module is importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.cli import main

if __name__ == "__main__":
    main()

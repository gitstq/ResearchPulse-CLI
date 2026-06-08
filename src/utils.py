#!/usr/bin/env python3
"""
ResearchPulse-CLI — Utility Functions
工具函数 — 终端颜色、格式化输出、Banner等

Zero external dependencies — Pure Python 3.8+ standard library only.
"""

import os
import sys
from datetime import datetime


class Color:
    """Terminal color codes."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"

    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"

    @classmethod
    def disable(cls):
        """Disable all colors (for non-TTY environments)."""
        for attr in dir(cls):
            if attr.isupper():
                setattr(cls, attr, "")


def is_color_enabled() -> bool:
    """Check if terminal supports colors."""
    if not sys.stdout.isatty():
        return False
    # Check NO_COLOR environment variable
    if os.environ.get("NO_COLOR"):
        return False
    return True


def print_banner():
    """Print the ResearchPulse-CLI banner."""
    banner = f"""
{Color.CYAN}╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║  🔍 {Color.BOLD}ResearchPulse-CLI{Color.RESET}{Color.CYAN} v1.0.0                                ║
║  {Color.DIM}Lightweight Terminal AI Multi-Source Information          {Color.CYAN}║
║  {Color.DIM}Aggregation & Deep Research Engine                       {Color.CYAN}║
║                                                              ║
║  {Color.GREEN}✓{Color.CYAN} Zero Dependencies  {Color.GREEN}✓{Color.CYAN} Pure Python  {Color.GREEN}✓{Color.CYAN} Multi-Source  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝{Color.RESET}
"""
    print(banner)


def print_success(msg: str):
    """Print a success message."""
    print(f"{Color.GREEN}{msg}{Color.RESET}")


def print_error(msg: str):
    """Print an error message."""
    print(f"{Color.RED}{msg}{Color.RESET}", file=sys.stderr)


def print_warning(msg: str):
    """Print a warning message."""
    print(f"{Color.YELLOW}{msg}{Color.RESET}")


def print_info(msg: str):
    """Print an info message."""
    print(f"{Color.CYAN}{msg}{Color.RESET}")


def print_table(rows: list, headers: list):
    """Print a formatted table."""
    if not rows or not headers:
        return

    # Calculate column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            if i < len(col_widths):
                col_widths[i] = max(col_widths[i], len(str(cell)))

    # Print header
    header_line = " | ".join(
        f"{Color.BOLD}{h.ljust(col_widths[i])}{Color.RESET}"
        for i, h in enumerate(headers)
    )
    separator = "-+-".join("-" * w for w in col_widths)

    print(header_line)
    print(separator)

    # Print rows
    for row in rows:
        row_line = " | ".join(
            str(cell).ljust(col_widths[i]) if i < len(col_widths) else str(cell)
            for i, cell in enumerate(row)
        )
        print(row_line)


def format_duration(seconds: float) -> str:
    """Format duration in human-readable form."""
    if seconds < 1:
        return f"{int(seconds * 1000)}ms"
    elif seconds < 60:
        return f"{seconds:.1f}s"
    else:
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}m {secs}s"


def truncate(text: str, max_length: int = 80, suffix: str = "...") -> str:
    """Truncate text to max length."""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def progress_bar(current: int, total: int, width: int = 30, prefix: str = "") -> str:
    """Generate a progress bar string."""
    if total == 0:
        return f"{prefix} [{'=' * width}] 0%"

    ratio = current / total
    filled = int(width * ratio)
    bar = "█" * filled + "░" * (width - filled)
    percent = int(ratio * 100)

    return f"{prefix} [{Color.GREEN}{bar}{Color.RESET}] {percent}%"


# Disable colors if terminal doesn't support them
if not is_color_enabled():
    Color.disable()

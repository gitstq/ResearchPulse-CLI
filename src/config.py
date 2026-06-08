#!/usr/bin/env python3
"""
ResearchPulse-CLI — Configuration Manager
配置管理器 — 管理用户配置和搜索历史

Zero external dependencies — Pure Python 3.8+ standard library only.
"""

import os
import json
from datetime import datetime
from typing import Dict, List, Any, Optional


class ConfigManager:
    """Manages user configuration and search history."""

    DEFAULT_CONFIG = {
        "default_sources": "web,github",
        "default_limit": 10,
        "default_depth": "standard",
        "timeout": 15,
        "output_dir": "./output",
        "history_enabled": True,
        "max_history": 100,
        "language": "en",
        "color_enabled": True,
        "date_format": "%Y-%m-%d",
    }

    def __init__(self, config_dir: Optional[str] = None):
        if config_dir is None:
            config_dir = os.path.expanduser("~/.researchpulse")

        self.config_dir = config_dir
        self.config_file = os.path.join(config_dir, "config.json")
        self.history_file = os.path.join(config_dir, "history.json")

        # Ensure config directory exists
        os.makedirs(config_dir, exist_ok=True)

        # Load or create config
        self._config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file."""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    # Merge with defaults
                    config = {**self.DEFAULT_CONFIG, **loaded}
                    return config
            except (json.JSONDecodeError, IOError):
                pass

        return dict(self.DEFAULT_CONFIG)

    def _save_config(self):
        """Save configuration to file."""
        try:
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(self._config, f, indent=2, ensure_ascii=False)
        except IOError:
            pass

    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value."""
        return self._config.get(key, default)

    def set(self, key: str, value: Any):
        """Set a configuration value."""
        self._config[key] = value
        self._save_config()

    def list_settings(self) -> Dict[str, str]:
        """List all configuration settings."""
        return {k: str(v) for k, v in self._config.items()}

    def add_history(self, action_type: str, query: str, result: Any):
        """Add an entry to search history."""
        if not self._config.get("history_enabled", True):
            return

        history = self._load_history()

        entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": action_type,
            "query": query,
            "result": str(result) if result else "",
        }

        history.insert(0, entry)

        # Trim to max history size
        max_hist = self._config.get("max_history", 100)
        history = history[:max_hist]

        self._save_history(history)

    def get_history(self, limit: int = 20) -> List[Dict]:
        """Get recent history entries."""
        history = self._load_history()
        return history[:limit]

    def clear_history(self):
        """Clear all history."""
        self._save_history([])

    def _load_history(self) -> List[Dict]:
        """Load history from file."""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                pass
        return []

    def _save_history(self, history: List[Dict]):
        """Save history to file."""
        try:
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(history, f, indent=2, ensure_ascii=False)
        except IOError:
            pass

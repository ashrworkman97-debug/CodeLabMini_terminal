"""Platform-aware per-user storage locations for CLM-1."""
from __future__ import annotations

import os
import sys
from pathlib import Path, PurePosixPath
from typing import Mapping, Optional


def _xdg_directory(name: str, fallback: Path, env: Mapping[str, str]) -> Path:
    """Return an absolute XDG directory override or the legacy fallback."""
    value = env.get(name, "")
    if value:
        candidate = Path(value)
        if PurePosixPath(value).is_absolute():
            return candidate
    return fallback


def get_app_dir(
    home: Optional[Path] = None,
    system: Optional[str] = None,
    env: Optional[Mapping[str, str]] = None,
) -> Path:
    """Resolve the platform-specific directory used for CLM application files."""
    home = Path(home or Path.home())
    system = system or sys.platform
    env = os.environ if env is None else env
    if system == "win32":
        return Path(env.get("LOCALAPPDATA", str(home / "AppData" / "Local"))) / "CLM-1"
    if system == "darwin":
        return home / "Library" / "Application Support" / "CLM-1"
    data_home = _xdg_directory("XDG_DATA_HOME", home / ".local" / "share", env)
    return data_home / "clm-1"


def get_config_dir(
    home: Optional[Path] = None,
    system: Optional[str] = None,
    env: Optional[Mapping[str, str]] = None,
) -> Path:
    """Resolve the platform-specific directory used for CLM user configuration."""
    home = Path(home or Path.home())
    system = system or sys.platform
    env = os.environ if env is None else env
    if system == "win32":
        return Path(env.get("APPDATA", str(home / "AppData" / "Roaming"))) / "CLM-1"
    if system == "darwin":
        return home / "Library" / "Application Support" / "CLM-1" / "Config"
    config_home = _xdg_directory("XDG_CONFIG_HOME", home / ".config", env)
    return config_home / "clm-1"


APP_DIR = get_app_dir()
CONFIG_DIR = get_config_dir()

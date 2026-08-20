"""Validated runtime configuration."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def parse_bool(value: str) -> bool:
    normalized = value.strip().lower()
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"Unsupported boolean value: {value!r}")


@dataclass(frozen=True)
class Settings:
    headless: bool = True
    timeout_seconds: int = 15
    region: str = "South"
    artifact_dir: Path = Path("artifacts")

    @classmethod
    def from_env(cls) -> Settings:
        timeout = int(os.getenv("WORKFLOW_TIMEOUT", "15"))
        if timeout < 1 or timeout > 120:
            raise ValueError("WORKFLOW_TIMEOUT must be between 1 and 120 seconds")
        region = os.getenv("WORKFLOW_REGION", "South").strip()
        if region not in {"North", "South", "East", "West"}:
            raise ValueError("WORKFLOW_REGION must be North, South, East, or West")
        return cls(
            headless=parse_bool(os.getenv("WORKFLOW_HEADLESS", "true")),
            timeout_seconds=timeout,
            region=region,
            artifact_dir=Path(os.getenv("WORKFLOW_ARTIFACT_DIR", "artifacts")),
        )

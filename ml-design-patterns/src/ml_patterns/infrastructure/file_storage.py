"""File storage for experiment results."""

import json
from pathlib import Path
from typing import Any, cast

from ml_patterns.domain.results import ExperimentResult


class FileStorage:
    """Stores experiment results to files."""

    def __init__(self, base_path: str = "artifacts") -> None:
        self._base_path = Path(base_path)
        self._base_path.mkdir(parents=True, exist_ok=True)

    def save_result(self, result: ExperimentResult) -> None:
        """Save experiment result to JSON file."""
        filepath = self._base_path / f"{result.experiment_id}.json"
        with open(filepath, "w") as f:
            json.dump(result.to_dict(), f, indent=2)

    def load_result(self, experiment_id: str) -> dict[str, Any] | None:
        """Load experiment result from file."""
        filepath = self._base_path / f"{experiment_id}.json"
        if not filepath.exists():
            return None
        with open(filepath) as f:
            return cast(dict[str, Any], json.load(f))

    def list_results(self) -> list[str]:
        """List all stored experiment IDs."""
        return [f.stem for f in self._base_path.glob("*.json")]

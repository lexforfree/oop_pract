"""Chain of Responsibility pattern for data validation."""

from abc import ABC, abstractmethod
from typing import Any

import numpy as np
import pandas as pd


class ValidationResult:
    """Result of a validation check."""

    def __init__(self, is_valid: bool, error_message: str | None = None) -> None:
        self.is_valid = is_valid
        self.error_message = error_message


class ValidationHandler(ABC):
    """Handler in the validation chain."""

    def __init__(self) -> None:
        self._next: ValidationHandler | None = None

    def set_next(self, handler: "ValidationHandler") -> "ValidationHandler":
        """Set the next handler in the chain."""
        self._next = handler
        return handler

    def handle(self, data: Any) -> ValidationResult:
        """Handle the validation request."""
        result = self._validate(data)
        if not result.is_valid:
            return result
        if self._next is not None:
            return self._next.handle(data)
        return ValidationResult(True)

    @abstractmethod
    def _validate(self, data: Any) -> ValidationResult:
        """Perform validation logic."""


class SchemaCheck(ValidationHandler):
    """Check that data has expected schema."""

    def _validate(self, data: Any) -> ValidationResult:
        if not isinstance(data, (pd.DataFrame, np.ndarray)):
            return ValidationResult(False, "Data must be DataFrame or ndarray")
        return ValidationResult(True)


class MissingValuesCheck(ValidationHandler):
    """Check for missing values."""

    def _validate(self, data: Any) -> ValidationResult:
        if isinstance(data, pd.DataFrame):
            if data.isnull().any().any():
                return ValidationResult(False, "Data contains missing values")
        elif isinstance(data, np.ndarray):
            if np.isnan(data).any():
                return ValidationResult(False, "Data contains NaN values")
        return ValidationResult(True)


class TargetCheck(ValidationHandler):
    """Check that target values are valid."""

    def __init__(self, target_column: str | None = None) -> None:
        super().__init__()
        self._target_column = target_column

    def _validate(self, data: Any) -> ValidationResult:
        if isinstance(data, pd.DataFrame) and self._target_column:
            if self._target_column not in data.columns:
                return ValidationResult(False, f"Target column '{self._target_column}' not found")
        return ValidationResult(True)


class ClassBalanceCheck(ValidationHandler):
    """Check for class imbalance."""

    def __init__(self, min_samples_per_class: int = 5) -> None:
        super().__init__()
        self._min_samples = min_samples_per_class

    def _validate(self, data: Any) -> ValidationResult:
        if isinstance(data, pd.DataFrame):
            # Assume last column is target
            target = data.iloc[:, -1]
            value_counts = target.value_counts()
            if (value_counts < self._min_samples).any():
                return ValidationResult(
                    False, f"Class imbalance detected: {value_counts.to_dict()}"
                )
        return ValidationResult(True)

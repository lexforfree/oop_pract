"""Dataset representation."""

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class Dataset:
    """Dataset for ML experiments."""

    X_train: np.ndarray
    X_test: np.ndarray
    y_train: np.ndarray
    y_test: np.ndarray
    feature_names: list[str]
    target_name: str

    @property
    def n_features(self) -> int:
        """Number of features."""
        return int(self.X_train.shape[1])

    @property
    def n_samples_train(self) -> int:
        """Number of training samples."""
        return int(self.X_train.shape[0])

    @property
    def n_samples_test(self) -> int:
        """Number of test samples."""
        return int(self.X_test.shape[0])

    def to_dataframe(self) -> pd.DataFrame:
        """Convert training data to DataFrame."""
        df = pd.DataFrame(self.X_train, columns=self.feature_names)
        df[self.target_name] = self.y_train
        return df

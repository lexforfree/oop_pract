"""Data loading component."""

from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split

from ml_patterns.domain.dataset import Dataset


class DataLoader:
    """Loads and splits datasets."""

    @staticmethod
    def load(
        dataset_name: str,
        test_size: float = 0.2,
        random_state: int = 42,
    ) -> Dataset:
        """Load a supported dataset and create a stratified split."""
        loaders = {
            "iris": load_iris,
            "breast_cancer": load_breast_cancer,
        }
        try:
            data = loaders[dataset_name]()
        except KeyError as error:
            available = ", ".join(loaders)
            raise ValueError(f"Unknown dataset: {dataset_name}. Available: {available}") from error

        X_train, X_test, y_train, y_test = train_test_split(
            data.data,
            data.target,
            test_size=test_size,
            random_state=random_state,
            stratify=data.target,
        )
        return Dataset(
            X_train=X_train,
            X_test=X_test,
            y_train=y_train,
            y_test=y_test,
            feature_names=list(data.feature_names),
            target_name="target",
        )

    @staticmethod
    def load_iris(test_size: float = 0.2, random_state: int = 42) -> Dataset:
        """Load Iris dataset."""
        return DataLoader.load("iris", test_size, random_state)

    @staticmethod
    def load_breast_cancer(test_size: float = 0.2, random_state: int = 42) -> Dataset:
        """Load Breast Cancer dataset."""
        return DataLoader.load("breast_cancer", test_size, random_state)

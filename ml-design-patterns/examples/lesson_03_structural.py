"""Lesson 3: Structural Design Patterns.

Demonstrates Adapter, Decorator, Facade, Proxy, and Composite patterns
in the context of ML pipeline integration.
"""

import numpy as np
from sklearn.linear_model import LogisticRegression

from ml_patterns.structural.adapter import ExternalModelAdapter
from ml_patterns.structural.composite import (
    FeatureSelector,
    FillMissingValues,
    PreprocessingPipeline,
    StandardScalerStep,
)
from ml_patterns.structural.decorator import log_call, timed
from ml_patterns.structural.facade import ExperimentFacade
from ml_patterns.structural.proxy import CachedModelProxy, LazyModelProxy


def main() -> None:
    print("=" * 60)
    print("Lesson 3: Structural Design Patterns")
    print("=" * 60)

    # 1. Adapter Pattern
    print("\n1. Adapter Pattern - External Model Integration")
    print("-" * 40)

    class DummyExternalModel:
        """Simulates external model with different interface."""

        def train_model(self, features: np.ndarray, labels: np.ndarray) -> None:
            print("  External model training...")

        def infer(self, features: np.ndarray) -> np.ndarray:
            print("  External model inferring...")
            return np.array([0] * len(features))

    external = DummyExternalModel()
    adapter = ExternalModelAdapter(external)

    X = np.array([[1.0, 2.0], [3.0, 4.0]])
    y = np.array([0, 1])

    adapter.fit(X, y)
    predictions = adapter.predict(X)
    print(f"Predictions: {predictions}")

    # 2. Decorator Pattern
    print("\n2. Decorator Pattern - Adding Behavior")
    print("-" * 40)

    @timed
    @log_call
    def train_model(X: np.ndarray, y: np.ndarray) -> None:
        """Simulated training function."""
        import time

        time.sleep(0.1)
        print("  Training completed")

    train_model(X, y)

    # 3. Facade Pattern
    print("\n3. Facade Pattern - Simplified Interface")
    print("-" * 40)

    facade = ExperimentFacade.default()
    result = facade.run(
        dataset_name="iris",
        model_type="logistic_regression",
        metric="accuracy",
    )
    print(f"Experiment result: {result}")

    # 4. Proxy Pattern
    print("\n4. Proxy Pattern - Lazy Loading and Caching")
    print("-" * 40)

    # Lazy loading proxy
    class DummyLazyModel:
        def __init__(self) -> None:
            print("  Model loaded!")
            self._trained = False

        def fit(self, X: np.ndarray, y: np.ndarray) -> None:
            self._trained = True

        def predict(self, X: np.ndarray) -> np.ndarray:
            return np.array([0] * len(X))

    lazy_proxy = LazyModelProxy("dummy_path.pkl")
    print(f"Lazy proxy created; model loaded: {lazy_proxy.is_loaded}")

    # For demo, we'll use a simpler approach
    model = LogisticRegression()
    model.fit(X, y)

    # Caching proxy
    cached_proxy = CachedModelProxy(model)
    X_test = np.array([[1.0, 2.0], [3.0, 4.0]])

    pred1 = cached_proxy.predict(X_test)
    print(f"First prediction (computed): {pred1}")

    pred2 = cached_proxy.predict(X_test)
    print(f"Second prediction (cached): {pred2}")

    print(f"Cache size: {len(cached_proxy._cache)}")

    # 5. Composite Pattern
    print("\n5. Composite Pattern - Preprocessing Pipeline")
    print("-" * 40)

    # Create data with missing values
    X_with_missing = np.array(
        [
            [1.0, 2.0, 3.0],
            [np.nan, 5.0, 6.0],
            [7.0, 8.0, 9.0],
        ]
    )

    pipeline = (
        PreprocessingPipeline()
        .add_step(FillMissingValues(strategy="mean"))
        .add_step(StandardScalerStep())
        .add_step(FeatureSelector(indices=[0, 1]))
    )

    X_processed = pipeline.fit_transform(X_with_missing)
    print(f"Original shape: {X_with_missing.shape}")
    print(f"Processed shape: {X_processed.shape}")
    print(f"Processed data:\n{X_processed}")

    # Remove a step
    pipeline.remove_step(2)  # Remove FeatureSelector
    X_processed_2 = pipeline.fit_transform(X_with_missing)
    print(f"After removal shape: {X_processed_2.shape}")

    print("\n" + "=" * 60)
    print("Lesson 3 Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()

"""Lesson 1: Creational Design Patterns.

Demonstrates Factory, Builder, Abstract Factory, and Prototype patterns
in the context of ML experiment configuration.
"""

from ml_patterns.creational.abstract_factory import ClassicMLFactory, SimpleMLFactory
from ml_patterns.creational.builder import ExperimentConfigBuilder
from ml_patterns.creational.factory import ModelFactory
from ml_patterns.creational.prototype import ConfigPrototype
from ml_patterns.domain.config import MetricType


def main() -> None:
    print("=" * 60)
    print("Lesson 1: Creational Design Patterns")
    print("=" * 60)

    # 1. Factory Method
    print("\n1. Factory Method - Creating Models")
    print("-" * 40)

    logistic_model = ModelFactory.create("logistic_regression", random_state=42)
    print(f"Created: {type(logistic_model).__name__}")

    tree_model = ModelFactory.create("decision_tree", random_state=42)
    print(f"Created: {type(tree_model).__name__}")

    # Try unknown model type
    try:
        ModelFactory.create("unknown_model")
    except ValueError as e:
        print(f"Error: {e}")

    # 2. Builder
    print("\n2. Builder - Building Experiment Configuration")
    print("-" * 40)

    config = (
        ExperimentConfigBuilder()
        .model("logistic_regression")
        .test_size(0.2)
        .metric("accuracy")
        .random_state(42)
        .scale_features()
        .experiment_id("exp_001")
        .build()
    )
    print(f"Configuration: {config}")

    # Invalid configuration
    try:
        (
            ExperimentConfigBuilder()
            .test_size(1.5)  # Invalid: > 1
            .build()
        )
    except ValueError as e:
        print(f"Validation error: {e}")

    # 3. Abstract Factory
    print("\n3. Abstract Factory - Component Families")
    print("-" * 40)

    classic_factory = ClassicMLFactory()
    classic_model = classic_factory.create_model()
    classic_preprocessor = classic_factory.create_preprocessor()
    classic_evaluator = classic_factory.create_evaluator()

    print(f"Classic factory - Model: {type(classic_model).__name__}")
    print(f"Classic factory - Preprocessor: {type(classic_preprocessor).__name__}")
    print(f"Classic factory - Evaluator: {type(classic_evaluator).__name__}")

    simple_factory = SimpleMLFactory()
    simple_model = simple_factory.create_model()
    simple_preprocessor = simple_factory.create_preprocessor()

    print(f"Simple factory - Model: {type(simple_model).__name__}")
    print(f"Simple factory - Preprocessor: {type(simple_preprocessor).__name__}")

    # 4. Prototype
    print("\n4. Prototype - Cloning Configurations")
    print("-" * 40)

    base_config = (
        ExperimentConfigBuilder()
        .model("logistic_regression")
        .test_size(0.2)
        .metric("accuracy")
        .random_state(42)
        .experiment_id("base_exp")
        .build()
    )

    prototype = ConfigPrototype(base_config)

    # Clone with changes
    variant1 = prototype.clone(experiment_id="variant_1", metric=MetricType.F1)
    print(f"Original: {base_config.experiment_id}, metric={base_config.metric.value}")
    print(f"Variant 1: {variant1.experiment_id}, metric={variant1.metric.value}")

    variant2 = prototype.clone(experiment_id="variant_2", test_size=0.3)
    print(f"Variant 2: {variant2.experiment_id}, test_size={variant2.test_size}")

    print("\n" + "=" * 60)
    print("Lesson 1 Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()

"""State pattern for experiment lifecycle management."""

from abc import ABC, abstractmethod

from ml_patterns.domain.experiment import Experiment, ExperimentStatus


class ExperimentState(ABC):
    """Base state for experiment."""

    @abstractmethod
    def start_validation(self, experiment: Experiment) -> None:
        """Start validation phase."""

    @abstractmethod
    def start_training(self, experiment: Experiment) -> None:
        """Start training phase."""

    @abstractmethod
    def start_evaluation(self, experiment: Experiment) -> None:
        """Start evaluation phase."""

    @abstractmethod
    def complete(self, experiment: Experiment) -> None:
        """Complete the experiment."""

    @abstractmethod
    def fail(self, experiment: Experiment, error: str) -> None:
        """Mark experiment as failed."""


class CreatedState(ExperimentState):
    """Initial state of experiment."""

    def start_validation(self, experiment: Experiment) -> None:
        experiment.transition_to(ExperimentStatus.VALIDATING)

    def start_training(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start training from Created state")

    def start_evaluation(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start evaluation from Created state")

    def complete(self, experiment: Experiment) -> None:
        raise ValueError("Cannot complete from Created state")

    def fail(self, experiment: Experiment, error: str) -> None:
        experiment.set_error(error)


class ValidatingState(ExperimentState):
    """State during validation."""

    def start_validation(self, experiment: Experiment) -> None:
        raise ValueError("Already validating")

    def start_training(self, experiment: Experiment) -> None:
        experiment.transition_to(ExperimentStatus.TRAINING)

    def start_evaluation(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start evaluation from Validating state")

    def complete(self, experiment: Experiment) -> None:
        raise ValueError("Cannot complete from Validating state")

    def fail(self, experiment: Experiment, error: str) -> None:
        experiment.set_error(error)


class TrainingState(ExperimentState):
    """State during training."""

    def start_validation(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start validation from Training state")

    def start_training(self, experiment: Experiment) -> None:
        raise ValueError("Already training")

    def start_evaluation(self, experiment: Experiment) -> None:
        experiment.transition_to(ExperimentStatus.EVALUATING)

    def complete(self, experiment: Experiment) -> None:
        raise ValueError("Cannot complete from Training state")

    def fail(self, experiment: Experiment, error: str) -> None:
        experiment.set_error(error)


class EvaluatingState(ExperimentState):
    """State during evaluation."""

    def start_validation(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start validation from Evaluating state")

    def start_training(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start training from Evaluating state")

    def start_evaluation(self, experiment: Experiment) -> None:
        raise ValueError("Already evaluating")

    def complete(self, experiment: Experiment) -> None:
        experiment.transition_to(ExperimentStatus.COMPLETED)

    def fail(self, experiment: Experiment, error: str) -> None:
        experiment.set_error(error)


class CompletedState(ExperimentState):
    """Final completed state."""

    def start_validation(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start validation from Completed state")

    def start_training(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start training from Completed state")

    def start_evaluation(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start evaluation from Completed state")

    def complete(self, experiment: Experiment) -> None:
        raise ValueError("Already completed")

    def fail(self, experiment: Experiment, error: str) -> None:
        raise ValueError("Cannot fail from Completed state")


class FailedState(ExperimentState):
    """Final failed state."""

    def start_validation(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start validation from Failed state")

    def start_training(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start training from Failed state")

    def start_evaluation(self, experiment: Experiment) -> None:
        raise ValueError("Cannot start evaluation from Failed state")

    def complete(self, experiment: Experiment) -> None:
        raise ValueError("Cannot complete from Failed state")

    def fail(self, experiment: Experiment, error: str) -> None:
        raise ValueError("Already failed")


class ExperimentStateManager:
    """Manages experiment state transitions."""

    _states: dict[ExperimentStatus, ExperimentState] = {
        ExperimentStatus.CREATED: CreatedState(),
        ExperimentStatus.VALIDATING: ValidatingState(),
        ExperimentStatus.TRAINING: TrainingState(),
        ExperimentStatus.EVALUATING: EvaluatingState(),
        ExperimentStatus.COMPLETED: CompletedState(),
        ExperimentStatus.FAILED: FailedState(),
    }

    @classmethod
    def get_state(cls, status: ExperimentStatus) -> ExperimentState:
        """Get state object for status."""
        return cls._states[status]

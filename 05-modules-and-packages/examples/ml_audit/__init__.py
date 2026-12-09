"""Учебный пакет для аудита небольшого датасета."""

from .dataset import Observation, load_demo_dataset
from .metrics import class_counts

__all__ = ["Observation", "class_counts", "load_demo_dataset"]
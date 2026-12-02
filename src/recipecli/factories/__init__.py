"""Фабрики операций над ингредиентами."""

from .fabric import create_heater, create_marinator, create_pipeline, create_slicer

__all__ = [
    "create_heater",
    "create_marinator",
    "create_pipeline",
    "create_slicer"
]


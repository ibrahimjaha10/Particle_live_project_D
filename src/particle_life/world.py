"""Randbehandlung für die Torus-Welt."""

import numpy as np


def wrap(positions: np.ndarray, world_size: float) -> np.ndarray:
    """Hält Positionen per Modulo in [0, world_size)."""
    return positions % world_size


def shortest_difference(delta: np.ndarray, world_size: float) -> np.ndarray:
    """Berechnet den kürzesten Abstand über den Rand."""
    return (delta + world_size / 2) % world_size - world_size / 2

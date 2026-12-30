"""Die Welt hat keinen Rand: Wer rechts rausfliegt, kommt links wieder rein."""

import numpy as np


def wrap(positions, world_size):
    """Holt Positionen, die die Welt verlassen haben, von der anderen Seite zurück."""
    return positions % world_size


def shortest_difference(difference, world_size):
    """Gibt die kürzeste Differenz zwischen zwei Koordinaten zurück, auch über den Rand.

    Beispiel mit world_size 1.0: Von 0.95 nach 0.05 sind es direkt -0.9,
    über den Rand nur +0.1.
    """
    half = world_size / 2
    if difference > half:
        return difference - world_size
    if difference < -half:
        return difference + world_size
    return difference


def shortest_differences(differences, world_size):
    """Wie shortest_difference(), aber für ein ganzes NumPy-Array."""
    half = world_size / 2
    differences = np.where(differences > half, differences - world_size, differences)
    differences = np.where(differences < -half, differences + world_size, differences)
    return differences

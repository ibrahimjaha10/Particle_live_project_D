"""Kraft zwischen zwei Partikeln."""

import math

import numpy as np


def force(distance, attraction, config):
    """Gibt die Kraft zurück, die ein Partikel von einem anderen spürt.

    Positiv heißt Anziehung, negativ heißt Abstoßung.

    - näher als repulsion_range: immer Abstoßung, am stärksten bei Abstand 0
    - bis interaction_range: ein Sinusbogen, Höhe und Vorzeichen kommen aus
      attraction (dem Wert aus der Matrix)
    - ab interaction_range: keine Kraft
    """
    if distance >= config.interaction_range:
        return 0.0
    if distance < config.repulsion_range:
        return -config.repulsion_strength * (1 - distance / config.repulsion_range)
    width = config.interaction_range - config.repulsion_range
    part = (distance - config.repulsion_range) / width
    return attraction * math.sin(math.pi * part)


def forces_for_distances(distances, attractions, config):
    """Dieselbe Regel wie force(), aber für ganze NumPy-Arrays auf einmal."""
    width = config.interaction_range - config.repulsion_range
    part = (distances - config.repulsion_range) / width
    attraction_part = attractions * np.sin(np.pi * part)
    repulsion_part = -config.repulsion_strength * (1 - distances / config.repulsion_range)

    forces = np.where(distances < config.repulsion_range, repulsion_part, attraction_part)
    forces = np.where(distances >= config.interaction_range, 0.0, forces)
    return forces

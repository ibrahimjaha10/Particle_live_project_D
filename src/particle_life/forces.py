"""Kraft zwischen zwei Partikeln."""

import math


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

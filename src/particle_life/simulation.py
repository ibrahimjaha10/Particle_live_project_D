"""Die Klasse Simulation hält alle Partikel und bewegt sie."""

import math

import numpy as np

from particle_life.forces import force
from particle_life.world import shortest_difference


class Simulation:
    """Viele Partikel in einer 2D-Welt, die sich anziehen oder abstoßen.

    Der Zustand liegt in NumPy-Arrays:
    - positions: Form (N, 2), x und y jedes Partikels
    - velocities: Form (N, 2)
    - types: Form (N,), eine Zahl von 0 bis n_types - 1
    - matrix: Form (n_types, n_types), matrix[a, b] sagt, wie Typ a auf Typ b reagiert
    """

    def __init__(self, config):
        config.check()
        self.config = config
        self.rng = np.random.default_rng(config.seed)
        if config.matrix is not None:
            self.matrix = np.array(config.matrix, dtype=float)
        else:
            self.new_matrix()
        self.reset()

    def new_matrix(self):
        """Würfelt eine neue Matrix, die Partikel bleiben, wo sie sind."""
        n_types = self.config.n_types
        self.matrix = self.rng.uniform(-1.0, 1.0, size=(n_types, n_types))

    def reset(self):
        """Verteilt alle Partikel zufällig neu, würfelt ihre Typen und hält sie an."""
        n = self.config.n_particles
        self.positions = self.rng.uniform(0.0, self.config.world_size, size=(n, 2))
        self.velocities = np.zeros((n, 2))
        self.types = self.rng.integers(0, self.config.n_types, size=n)

    def compute_accelerations(self):
        """Summiert für jedes Partikel die Kräfte aller anderen Partikel.

        Einfache Version mit zwei Schleifen.
        """
        n = self.config.n_particles
        size = self.config.world_size
        accelerations = np.zeros((n, 2))
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                dx = shortest_difference(self.positions[j, 0] - self.positions[i, 0], size)
                dy = shortest_difference(self.positions[j, 1] - self.positions[i, 1], size)
                distance = math.sqrt(dx * dx + dy * dy)
                if distance == 0:
                    # gleicher Ort, also keine Richtung
                    continue
                attraction = self.matrix[self.types[i], self.types[j]]
                strength = force(distance, attraction, self.config)
                accelerations[i, 0] += strength * dx / distance
                accelerations[i, 1] += strength * dy / distance
        return accelerations

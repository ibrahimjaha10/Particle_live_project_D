"""Die Klasse Simulation hält alle Partikel und bewegt sie."""

import numpy as np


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

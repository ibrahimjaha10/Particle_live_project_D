"""Die Klasse Simulation hält alle Partikel und bewegt sie."""

import numpy as np

from particle_life.forces import forces_for_distances
from particle_life.world import shortest_differences, wrap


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

    def step(self):
        """Bewegt alle Partikel um einen Zeitschritt dt weiter."""
        config = self.config
        accelerations = self.compute_accelerations()

        # Reibung bremst jedes Partikel etwas ab
        self.velocities = self.velocities * (1 - config.friction * config.dt)
        self.velocities = self.velocities + accelerations * config.dt
        if config.noise > 0:
            random_push = self.rng.normal(0.0, config.noise, size=self.velocities.shape)
            self.velocities = self.velocities + random_push

        self.positions = self.positions + self.velocities * config.dt
        self.positions = wrap(self.positions, config.world_size)

    def compute_accelerations(self):
        """Summiert für jedes Partikel die Kräfte aller anderen Partikel.

        Statt zwei Schleifen rechnet NumPy mit Arrays der Form (N, N).
        Eintrag [i, j] gehört zum Paar "Partikel i spürt Partikel j".
        """
        config = self.config
        x = self.positions[:, 0]
        y = self.positions[:, 1]

        # Differenz von Partikel i (Zeile) zu Partikel j (Spalte)
        dx = x[np.newaxis, :] - x[:, np.newaxis]
        dy = y[np.newaxis, :] - y[:, np.newaxis]
        dx = shortest_differences(dx, config.world_size)
        dy = shortest_differences(dy, config.world_size)
        distances = np.sqrt(dx * dx + dy * dy)

        # Matrixwert für jedes Paar: Zeile ist der Typ von i, Spalte der Typ von j
        attractions = self.matrix[self.types[:, np.newaxis], self.types[np.newaxis, :]]
        strengths = forces_for_distances(distances, attractions, config)

        # ein Partikel mit sich selbst (Abstand 0) hat keine Richtung, also keine Kraft
        same_place = distances == 0
        strengths[same_place] = 0.0
        distances[same_place] = 1.0

        accelerations = np.zeros((config.n_particles, 2))
        accelerations[:, 0] = np.sum(strengths * dx / distances, axis=1)
        accelerations[:, 1] = np.sum(strengths * dy / distances, axis=1)
        return accelerations

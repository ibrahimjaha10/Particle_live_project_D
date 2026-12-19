"""Alle Einstellungen der Simulation an einer Stelle."""

from dataclasses import dataclass


@dataclass
class SimulationConfig:
    """Parameter für einen Simulationslauf.

    Die Welt ist ein Quadrat von 0 bis world_size. Alle Abstände haben dieselbe
    Einheit wie world_size.
    """

    n_particles: int = 1000
    n_types: int = 4
    world_size: float = 1.0
    interaction_range: float = 0.05
    repulsion_range: float = 0.015
    repulsion_strength: float = 10.0
    friction: float = 10.0
    dt: float = 0.01
    noise: float = 0.0
    seed: int | None = None
    matrix: list[list[float]] | None = None

    def check(self):
        """Wirft einen ValueError, wenn ein Wert keinen Sinn ergibt."""
        if self.n_particles < 1:
            raise ValueError("n_particles muss mindestens 1 sein")
        if self.n_types < 1:
            raise ValueError("n_types muss mindestens 1 sein")
        if self.interaction_range > self.world_size / 2:
            raise ValueError("interaction_range darf höchstens die halbe Welt sein")
        if self.repulsion_range <= 0 or self.repulsion_range >= self.interaction_range:
            raise ValueError("repulsion_range muss zwischen 0 und interaction_range liegen")
        if self.friction < 0 or self.friction * self.dt >= 1:
            raise ValueError("friction muss zwischen 0 und 1 / dt liegen")
        if self.noise < 0:
            raise ValueError("noise darf nicht negativ sein")
        if self.matrix is not None:
            if len(self.matrix) != self.n_types:
                raise ValueError("matrix braucht eine Zeile pro Typ")
            for row in self.matrix:
                if len(row) != self.n_types:
                    raise ValueError("matrix braucht eine Spalte pro Typ")

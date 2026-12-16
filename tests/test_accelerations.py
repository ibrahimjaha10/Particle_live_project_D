import numpy as np

from particle_life.config import SimulationConfig
from particle_life.simulation import Simulation


def two_particles(matrix, first, second):
    config = SimulationConfig(n_particles=2, n_types=2, matrix=matrix, seed=1)
    simulation = Simulation(config)
    simulation.positions = np.array([first, second], dtype=float)
    simulation.types = np.array([0, 1])
    return simulation


def test_attraction_pulls_both_particles_together():
    simulation = two_particles([[0.0, 1.0], [1.0, 0.0]], [0.50, 0.5], [0.53, 0.5])
    accelerations = simulation.compute_accelerations()
    assert accelerations[0, 0] > 0
    assert accelerations[1, 0] < 0


def test_no_force_outside_the_range():
    simulation = two_particles([[0.0, 1.0], [1.0, 0.0]], [0.2, 0.5], [0.6, 0.5])
    accelerations = simulation.compute_accelerations()
    assert np.all(accelerations == 0)


def test_asymmetric_matrix_gives_different_forces():
    # Typ 0 mag Typ 1, Typ 1 ist Typ 0 egal
    simulation = two_particles([[0.0, 1.0], [0.0, 0.0]], [0.50, 0.5], [0.53, 0.5])
    accelerations = simulation.compute_accelerations()
    assert accelerations[0, 0] > 0
    assert accelerations[1, 0] == 0

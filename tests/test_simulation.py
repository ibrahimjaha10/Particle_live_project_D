import numpy as np

from particle_life.config import SimulationConfig
from particle_life.simulation import Simulation


def test_arrays_have_the_right_shape():
    simulation = Simulation(SimulationConfig(n_particles=50, n_types=4, seed=1))
    assert simulation.positions.shape == (50, 2)
    assert simulation.velocities.shape == (50, 2)
    assert simulation.types.shape == (50,)
    assert simulation.matrix.shape == (4, 4)


def test_particles_start_inside_the_world():
    simulation = Simulation(SimulationConfig(n_particles=200, world_size=2.0, seed=1))
    assert simulation.positions.min() >= 0.0
    assert simulation.positions.max() < 2.0


def test_types_are_in_the_allowed_range():
    simulation = Simulation(SimulationConfig(n_particles=200, n_types=6, seed=1))
    assert simulation.types.min() >= 0
    assert simulation.types.max() <= 5


def test_same_seed_gives_same_start():
    first = Simulation(SimulationConfig(n_particles=100, seed=42))
    second = Simulation(SimulationConfig(n_particles=100, seed=42))
    assert np.array_equal(first.positions, second.positions)
    assert np.array_equal(first.types, second.types)
    assert np.array_equal(first.matrix, second.matrix)


def test_matrix_from_config_is_used():
    matrix = [[1.0, -0.5], [0.2, 0.0]]
    simulation = Simulation(SimulationConfig(n_types=2, matrix=matrix, seed=1))
    assert simulation.matrix.tolist() == matrix

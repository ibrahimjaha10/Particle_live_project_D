import pytest

from particle_life.config import SimulationConfig


def test_default_config_is_valid():
    config = SimulationConfig()
    config.check()


def test_zero_particles_are_rejected():
    with pytest.raises(ValueError):
        SimulationConfig(n_particles=0).check()


def test_interaction_range_larger_than_half_the_world_is_rejected():
    with pytest.raises(ValueError):
        SimulationConfig(world_size=1.0, interaction_range=0.6).check()


def test_repulsion_range_must_be_smaller_than_interaction_range():
    with pytest.raises(ValueError):
        SimulationConfig(interaction_range=0.05, repulsion_range=0.1).check()


def test_matrix_with_wrong_size_is_rejected():
    with pytest.raises(ValueError):
        SimulationConfig(n_types=2, matrix=[[1.0, 0.5]]).check()


def test_negative_friction_is_rejected():
    with pytest.raises(ValueError):
        SimulationConfig(friction=-1.0).check()


def test_too_much_friction_is_rejected():
    # friction * dt = 1 würde jedes Partikel in einem Schritt ganz anhalten
    with pytest.raises(ValueError):
        SimulationConfig(friction=100.0, dt=0.01).check()

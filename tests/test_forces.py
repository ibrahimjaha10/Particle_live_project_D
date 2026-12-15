import pytest

from particle_life.config import SimulationConfig
from particle_life.forces import force

CONFIG = SimulationConfig(interaction_range=0.05, repulsion_range=0.01, repulsion_strength=10.0)


def test_no_force_outside_interaction_range():
    assert force(0.05, 1.0, CONFIG) == 0.0
    assert force(0.2, -1.0, CONFIG) == 0.0


def test_strongest_repulsion_at_distance_zero():
    assert force(0.0, 1.0, CONFIG) == -10.0


def test_force_is_zero_at_repulsion_range():
    assert force(0.01, 1.0, CONFIG) == pytest.approx(0.0)


def test_strongest_attraction_in_the_middle():
    middle = (0.01 + 0.05) / 2
    assert force(middle, 0.5, CONFIG) == pytest.approx(0.5)

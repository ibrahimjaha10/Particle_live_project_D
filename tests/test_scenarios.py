import numpy as np
import pytest

from particle_life.config import SimulationConfig
from particle_life.simulation import Simulation
from particle_life.world import shortest_difference


def make_sim(matrix):
    config = SimulationConfig(
        n_particles=2,
        n_types=len(matrix),
        world_size=1.0,
        interaction_range=0.05,
        repulsion_range=0.01,
        repulsion_strength=10.0,
        matrix=matrix,
        noise=0.0,
    )
    return Simulation(config)


def test_attraction():
    sim = make_sim([[1.0]])
    sim.positions = np.array([[0.20, 0.5], [0.23, 0.5]])
    sim.types = np.array([0, 0])

    sim.step()

    assert sim.positions[0, 0] > 0.20
    assert sim.positions[1, 0] < 0.23


def test_repulsion():
    sim = make_sim([[-1.0]])
    sim.positions = np.array([[0.20, 0.5], [0.23, 0.5]])
    sim.types = np.array([0, 0])

    sim.step()

    assert sim.positions[0, 0] < 0.20
    assert sim.positions[1, 0] > 0.23


def test_out_of_range():
    sim = make_sim([[1.0]])
    sim.positions = np.array([[0.20, 0.5], [0.50, 0.5]])
    sim.types = np.array([0, 0])

    sim.step()

    assert sim.positions[0, 0] == pytest.approx(0.20)
    assert sim.positions[1, 0] == pytest.approx(0.50)


def test_short_range_repulsion():
    sim = make_sim([[1.0]])
    sim.positions = np.array([[0.20, 0.5], [0.205, 0.5]])
    sim.types = np.array([0, 0])

    sim.step()

    assert sim.positions[0, 0] < 0.20
    assert sim.positions[1, 0] > 0.205


def test_chaser_and_chased():
    sim = make_sim([[0.0, 1.0], [-1.0, 0.0]])
    sim.positions = np.array([[0.20, 0.5], [0.23, 0.5]])
    sim.types = np.array([0, 1])

    sim.step()

    assert sim.positions[0, 0] > 0.20
    assert sim.positions[1, 0] > 0.23


def test_attraction_across_boundary():
    sim = make_sim([[1.0]])
    sim.positions = np.array([[0.01, 0.5], [0.99, 0.5]])
    sim.types = np.array([0, 0])

    sim.step()

    dist_after = abs(shortest_difference(sim.positions[1, 0] - sim.positions[0, 0], 1.0))
    assert dist_after < 0.02
    assert sim.velocities[0, 0] < 0
    assert sim.velocities[1, 0] > 0

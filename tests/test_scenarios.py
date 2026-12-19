import numpy as np

from particle_life.config import SimulationConfig
from particle_life.forces import force
from particle_life.world import shortest_difference, wrap


def distance_between(pos_a, pos_b, world_size):
    diff = shortest_difference(pos_b - pos_a, world_size)
    return float(np.linalg.norm(diff))


def move_two_particles(pos_a, pos_b, type_a, type_b, config, step_size=0.001):
    diff = shortest_difference(pos_b - pos_a, config.world_size)
    dist = float(np.linalg.norm(diff))
    if dist == 0:
        return pos_a, pos_b

    direction = diff / dist
    force_on_a = force(dist, config.matrix[type_a][type_b], config)
    force_on_b = force(dist, config.matrix[type_b][type_a], config)

    new_a = wrap(pos_a + direction * force_on_a * step_size, config.world_size)
    new_b = wrap(pos_b - direction * force_on_b * step_size, config.world_size)
    return new_a, new_b


def test_attraction_reduces_distance():
    config = SimulationConfig(
        n_types=1,
        interaction_range=0.05,
        repulsion_range=0.01,
        matrix=[[1.0]],
    )
    pos_a = np.array([0.20, 0.5])
    pos_b = np.array([0.23, 0.5])

    new_a, new_b = move_two_particles(pos_a, pos_b, 0, 0, config)

    assert distance_between(new_a, new_b, config.world_size) < 0.03


def test_repulsion_increases_distance():
    config = SimulationConfig(
        n_types=1,
        interaction_range=0.05,
        repulsion_range=0.01,
        matrix=[[-1.0]],
    )
    pos_a = np.array([0.20, 0.5])
    pos_b = np.array([0.23, 0.5])

    new_a, new_b = move_two_particles(pos_a, pos_b, 0, 0, config)

    assert distance_between(new_a, new_b, config.world_size) > 0.03


def test_no_movement_outside_range():
    config = SimulationConfig(
        n_types=1,
        interaction_range=0.05,
        repulsion_range=0.01,
        matrix=[[1.0]],
    )
    pos_a = np.array([0.20, 0.5])
    pos_b = np.array([0.40, 0.5])

    new_a, new_b = move_two_particles(pos_a, pos_b, 0, 0, config)

    assert np.allclose(new_a, pos_a)
    assert np.allclose(new_b, pos_b)


def test_very_close_particles_push_apart():
    config = SimulationConfig(
        n_types=1,
        interaction_range=0.05,
        repulsion_range=0.01,
        matrix=[[1.0]],
    )
    pos_a = np.array([0.20, 0.5])
    pos_b = np.array([0.205, 0.5])

    new_a, new_b = move_two_particles(pos_a, pos_b, 0, 0, config)

    assert distance_between(new_a, new_b, config.world_size) > 0.005


def test_hunter_and_prey():
    # Typ 0 (Jäger) wird von Typ 1 angezogen (+1.0), Typ 1 (Gejagter) flieht vor Typ 0 (-1.0)
    config = SimulationConfig(
        n_types=2,
        interaction_range=0.05,
        repulsion_range=0.01,
        matrix=[[0.0, 1.0], [-1.0, 0.0]],
    )
    pos_hunter = np.array([0.20, 0.5])
    pos_prey = np.array([0.23, 0.5])

    new_hunter, new_prey = move_two_particles(pos_hunter, pos_prey, 0, 1, config)

    # Beide bewegen sich nach rechts: Jäger folgt, Gejagter flieht
    assert new_hunter[0] > 0.20
    assert new_prey[0] > 0.23


def test_attraction_across_world_boundary():
    # Abstand über den Rand (x=0.02 und x=0.99) beträgt 0.03 (< interaction_range 0.05)
    config = SimulationConfig(
        n_types=1,
        world_size=1.0,
        interaction_range=0.05,
        repulsion_range=0.01,
        matrix=[[1.0]],
    )
    pos_a = np.array([0.02, 0.5])
    pos_b = np.array([0.99, 0.5])

    new_a, new_b = move_two_particles(pos_a, pos_b, 0, 0, config)

    assert new_a[0] < 0.02
    assert new_b[0] > 0.99
    assert distance_between(new_a, new_b, config.world_size) < 0.03

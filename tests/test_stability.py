import random

import numpy as np
import pytest

from particle_life.config import SimulationConfig
from particle_life.forces import force
from particle_life.world import shortest_difference, wrap

CONFIG = SimulationConfig(
    n_particles=2,
    n_types=2,
    world_size=1.0,
    interaction_range=0.05,
    repulsion_range=0.01,
    repulsion_strength=10.0,
    matrix=[[0.5, -0.5], [0.5, 0.2]],
)


def test_200_steps_with_noise():
    random.seed(0)
    pos_a = np.array([0.20, 0.5])
    pos_b = np.array([0.23, 0.5])
    vel_a = np.array([0.0, 0.0])
    vel_b = np.array([0.0, 0.0])
    types = [0, 1]

    for _ in range(200):
        diff = shortest_difference(pos_b - pos_a, CONFIG.world_size)
        dist = float(np.linalg.norm(diff))
        direction = diff / dist if dist > 0 else np.zeros(2)

        f_a = force(dist, CONFIG.matrix[types[0]][types[1]], CONFIG)
        f_b = force(dist, CONFIG.matrix[types[1]][types[0]], CONFIG)

        noise_a = np.array([random.uniform(-0.01, 0.01), random.uniform(-0.01, 0.01)])
        noise_b = np.array([random.uniform(-0.01, 0.01), random.uniform(-0.01, 0.01)])

        vel_a = vel_a * 0.9 + direction * f_a * 0.01 + noise_a
        vel_b = vel_b * 0.9 - direction * f_b * 0.01 + noise_b

        pos_a = wrap(pos_a + vel_a * 0.01, CONFIG.world_size)
        pos_b = wrap(pos_b + vel_b * 0.01, CONFIG.world_size)

    assert not np.isnan(pos_a).any()
    assert not np.isnan(pos_b).any()
    assert 0.0 <= pos_a[0] < CONFIG.world_size
    assert 0.0 <= pos_a[1] < CONFIG.world_size
    assert 0.0 <= pos_b[0] < CONFIG.world_size
    assert 0.0 <= pos_b[1] < CONFIG.world_size
    assert types == [0, 1]


def test_velocity_stays_bounded():
    pos_a = np.array([0.20, 0.5])
    pos_b = np.array([0.205, 0.5])
    vel_a = np.array([0.0, 0.0])
    vel_b = np.array([0.0, 0.0])

    for _ in range(200):
        diff = shortest_difference(pos_b - pos_a, CONFIG.world_size)
        dist = float(np.linalg.norm(diff))
        direction = diff / dist if dist > 0 else np.zeros(2)

        f_a = force(dist, CONFIG.matrix[0][1], CONFIG)
        f_b = force(dist, CONFIG.matrix[1][0], CONFIG)

        vel_a = vel_a * 0.9 + direction * f_a * 0.01
        vel_b = vel_b * 0.9 - direction * f_b * 0.01

        pos_a = wrap(pos_a + vel_a * 0.01, CONFIG.world_size)
        pos_b = wrap(pos_b + vel_b * 0.01, CONFIG.world_size)

    assert abs(vel_a[0]) < 10.0
    assert abs(vel_b[0]) < 10.0


def test_friction_stops_single_particle():
    pos = np.array([0.5, 0.5])
    vel = np.array([1.0, -0.5])

    for _ in range(200):
        vel = vel * 0.8
        pos = wrap(pos + vel * 0.01, CONFIG.world_size)

    assert vel[0] == pytest.approx(0.0)
    assert vel[1] == pytest.approx(0.0)

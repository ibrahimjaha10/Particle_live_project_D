import numpy as np

from particle_life.config import SimulationConfig
from particle_life.simulation import Simulation


def test_200_steps_with_noise():
    config = SimulationConfig(n_particles=30, seed=18, noise=0.5)
    sim = Simulation(config)
    start_types = sim.types.copy()

    for _ in range(200):
        sim.step()

    assert not np.isnan(sim.positions).any()
    assert not np.isnan(sim.velocities).any()
    assert np.all(sim.positions >= 0.0)
    assert np.all(sim.positions < config.world_size)
    assert np.array_equal(sim.types, start_types)


def test_velocity_stays_bounded():
    config = SimulationConfig(n_particles=30, world_size=0.3, seed=18)
    sim = Simulation(config)

    for _ in range(200):
        sim.step()

    assert np.all(np.abs(sim.velocities) < 10.0)


def test_friction_stops_single_particle():
    config = SimulationConfig(n_particles=1, seed=18, noise=0.0)
    sim = Simulation(config)
    sim.velocities = np.array([[1.0, -0.5]])
    start_speed = np.linalg.norm(sim.velocities)

    for _ in range(200):
        sim.step()

    assert np.linalg.norm(sim.velocities) < 0.001 * start_speed

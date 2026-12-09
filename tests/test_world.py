import numpy as np

from particle_life.world import shortest_difference, wrap


def test_wrap():
    positions = np.array([[-0.01, 10.2], [0.0, 5.0], [9.99, -1.5]])
    result = wrap(positions, world_size=10.0)
    expected = np.array([[9.99, 0.2], [0.0, 5.0], [9.99, 8.5]])

    assert np.allclose(result, expected)


def test_shortest_difference():
    deltas = np.array([9.0, -9.0, 2.0, -2.0])
    result = shortest_difference(deltas, world_size=10.0)
    expected = np.array([-1.0, 1.0, 2.0, -2.0])

    assert np.allclose(result, expected)

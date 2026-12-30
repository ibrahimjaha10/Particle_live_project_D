import numpy as np
import pytest

from particle_life.world import shortest_difference, shortest_differences, wrap


def test_wrap_moves_position_over_right_edge():
    positions = np.array([[1.2, 0.5]])
    assert wrap(positions, 1.0)[0, 0] == pytest.approx(0.2)


def test_wrap_moves_position_over_left_edge():
    positions = np.array([[-0.1, 0.5]])
    assert wrap(positions, 1.0)[0, 0] == pytest.approx(0.9)


def test_shortest_difference_without_edge():
    assert shortest_difference(0.3, 1.0) == pytest.approx(0.3)


def test_shortest_difference_over_the_edge():
    assert shortest_difference(-0.9, 1.0) == pytest.approx(0.1)
    assert shortest_difference(0.9, 1.0) == pytest.approx(-0.1)


def test_array_version_gives_same_differences():
    differences = np.array([-0.9, -0.5, -0.2, 0.0, 0.3, 0.6, 0.95])
    result = shortest_differences(differences, 1.0)
    for i in range(len(differences)):
        assert result[i] == pytest.approx(shortest_difference(differences[i], 1.0))

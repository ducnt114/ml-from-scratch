import ast
import inspect
import math

import pytest


@pytest.fixture
def ex(load_exercise):
    return load_exercise("ex01_functions")


@pytest.mark.parametrize(
    ("x", "a", "b", "expected"),
    [(0, 3, 2, 2), (1, 3, 2, 5), (-2, 0.5, 1, 0), (4, -1, 0, -4)],
)
def test_linear(ex, x, a, b, expected):
    assert ex.linear(x, a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("point_1", "point_2", "expected_a", "expected_b"),
    [
        ((0, 2), (1, 5), 3, 2),
        ((1, 1), (3, 5), 2, -1),
        ((-2, 4), (2, 4), 0, 4),
        ((2, 1), (0, 4), -1.5, 4),
    ],
)
def test_slope_intercept(ex, point_1, point_2, expected_a, expected_b):
    a, b = ex.slope_intercept(point_1, point_2)
    assert a == pytest.approx(expected_a)
    assert b == pytest.approx(expected_b)


def test_slope_intercept_rejects_vertical_line(ex):
    with pytest.raises(ValueError):
        ex.slope_intercept((1, 2), (1, 7))


@pytest.mark.parametrize(
    ("base", "n", "expected"),
    [(2, 10, 1024), (3, 0, 1), (5, 1, 5), (2, -3, 0.125), (-2, 3, -8), (1.5, 2, 2.25)],
)
def test_power(ex, base, n, expected):
    assert ex.power(base, n) == pytest.approx(expected)


def test_power_multiplies_in_a_loop_without_builtin_exponentiation(ex):
    assert ex.power(2, 3) == pytest.approx(8)
    nodes = list(ast.walk(ast.parse(inspect.getsource(ex.power))))
    assert not any(isinstance(node, ast.Pow) for node in nodes)
    called_names = [
        getattr(node.func, "id", getattr(node.func, "attr", None))
        for node in nodes
        if isinstance(node, ast.Call)
    ]
    assert "pow" not in called_names


@pytest.mark.parametrize(
    ("x", "base", "expected"),
    [(8, 2, 3), (1000, 10, 3), (1, 5, 0), (0.25, 2, -2), (81, 3, 4)],
)
def test_log_base(ex, x, base, expected):
    assert ex.log_base(x, base) == pytest.approx(expected)


@pytest.mark.parametrize("rate", [1.0, 0.07, 0.5, 0.01])
def test_doubling_time_makes_growth_reach_two(ex, rate):
    periods = ex.doubling_time(rate)
    assert (1 + rate) ** periods == pytest.approx(2)


def test_doubling_time_at_100_percent_is_one_period(ex):
    assert ex.doubling_time(1.0) == pytest.approx(1)


def test_log_of_product_matches_log_of_small_product(ex):
    assert ex.log_of_product([2, 4, 0.5]) == pytest.approx(math.log(4))


def test_log_of_product_survives_underflow(ex):
    result = ex.log_of_product([0.01] * 1000)
    assert math.isfinite(result)
    assert result == pytest.approx(1000 * math.log(0.01))

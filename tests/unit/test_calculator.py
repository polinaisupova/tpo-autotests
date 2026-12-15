"""Модульные тесты класса Calculator (pytest)."""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "src"))
from calculator import Calculator  # noqa: E402


@pytest.fixture
def calc():
    return Calculator()


# ---------- add ----------
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-4, -6, -10),
    (-7, 7, 0),
    (0, 0, 0),
    (1_000_000_000, 1, 1_000_000_001),
])
def test_add_integers(calc, a, b, expected):
    assert calc.add(a, b) == expected


def test_add_floats_uses_approx(calc):
    assert calc.add(0.1, 0.2) == pytest.approx(0.3)


# ---------- subtract / multiply ----------
@pytest.mark.parametrize("a, b, expected", [(10, 4, 6), (4, 10, -6), (-3, -3, 0), (2.5, 0.5, 2.0)])
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a, b, expected", [(3, 4, 12), (-3, 4, -12), (-3, -4, 12), (5, 0, 0), (0.5, 0.5, 0.25)])
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == pytest.approx(expected)


# ---------- divide ----------
@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (7, 2, 3.5),
    (-9, 3, -3),
    (0, 5, 0),
    (1, 3, 0.3333333333),
])
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a", [1, 0, -5, 2.5])
def test_divide_by_zero_raises(calc, a):
    with pytest.raises(ZeroDivisionError, match="Деление на ноль невозможно"):
        calc.divide(a, 0)


def test_divide_by_float_zero_raises(calc):
    with pytest.raises(ZeroDivisionError):
        calc.divide(10, 0.0)


# ---------- power ----------
@pytest.mark.parametrize("base, exp, expected", [(2, 10, 1024), (5, 0, 1), (2, -1, 0.5), (9, 0.5, 3)])
def test_power(calc, base, exp, expected):
    assert calc.power(base, exp) == pytest.approx(expected)


def test_power_zero_negative_exponent_raises(calc):
    with pytest.raises(ZeroDivisionError):
        calc.power(0, -2)


# ---------- is_prime_number ----------
@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97, 7919])
def test_is_prime_true(calc, n):
    assert calc.is_prime_number(n) is True


@pytest.mark.parametrize("n", [-7, 0, 1, 4, 9, 15, 25, 100, 7917])
def test_is_prime_false(calc, n):
    assert calc.is_prime_number(n) is False


@pytest.mark.parametrize("n", [2.0, "7", None, True])
def test_is_prime_wrong_type_raises(calc, n):
    with pytest.raises(TypeError):
        calc.is_prime_number(n)


# ---------- factorial ----------
@pytest.mark.parametrize("n, expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)])
def test_factorial(calc, n, expected):
    assert calc.factorial(n) == expected


def test_factorial_negative_raises(calc):
    with pytest.raises(ValueError):
        calc.factorial(-1)


# ---------- проверка входных данных ----------
@pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide", "power"])
@pytest.mark.parametrize("bad", ["5", None, [1], True])
def test_non_numeric_arguments_raise_type_error(calc, method, bad):
    with pytest.raises(TypeError):
        getattr(calc, method)(bad, 1)


@pytest.mark.parametrize("bad", [float("nan"), float("inf")])
def test_nan_and_inf_raise_value_error(calc, bad):
    with pytest.raises(ValueError):
        calc.add(bad, 1)


@pytest.mark.parametrize("n", [2.5, "3"])
def test_factorial_wrong_type_raises(calc, n):
    with pytest.raises(TypeError):
        calc.factorial(n)

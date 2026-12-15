"""Модуль с бизнес-логикой калькулятора (объект тестирования ЛР6)."""
import math
from numbers import Real


class Calculator:
    """Простой калькулятор с проверкой входных данных."""

    @staticmethod
    def _check_number(*values):
        for v in values:
            if isinstance(v, bool) or not isinstance(v, Real):
                raise TypeError(f"Ожидалось число, получено {type(v).__name__}")
            if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
                raise ValueError("Недопустимое значение: NaN или бесконечность")

    def add(self, a, b):
        self._check_number(a, b)
        return a + b

    def subtract(self, a, b):
        self._check_number(a, b)
        return a - b

    def multiply(self, a, b):
        self._check_number(a, b)
        return a * b

    def divide(self, a, b):
        self._check_number(a, b)
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b

    def power(self, base, exponent):
        self._check_number(base, exponent)
        if base == 0 and exponent < 0:
            raise ZeroDivisionError("Ноль нельзя возводить в отрицательную степень")
        return base ** exponent

    def is_prime_number(self, n):
        """Возвращает True, если n — простое число."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("Проверять на простоту можно только целые числа")
        if n < 2:
            return False
        if n < 4:
            return True
        if n % 2 == 0:
            return False
        for d in range(3, math.isqrt(n) + 1, 2):
            if n % d == 0:
                return False
        return True

    def factorial(self, n):
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("Факториал определён только для целых чисел")
        if n < 0:
            raise ValueError("Факториал отрицательного числа не определён")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

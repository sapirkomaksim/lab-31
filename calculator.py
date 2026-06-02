"""Модуль для базових математичних операцій."""

def add(a: float, b: float) -> float:
    """Додає два числа."""
    return a + b

def divide(a, b):
    """Ділить перше число на друге."""
    if b == 0:
        raise ValueError("Ділення на нуль неможливе!")
    return a / b
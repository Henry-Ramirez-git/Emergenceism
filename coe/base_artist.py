"""Artist-Interface plus deterministische Trigonometrie.

sin/cos der System-Bibliotheken dürfen sich je nach Rechner im letzten Bit
unterscheiden - in einem chaotischen System wächst das zu sichtbaren Unterschieden.
dsin/dcos benutzen nur + - * /, die nach IEEE 754 exakt definiert sind.
"""
import math
from abc import ABC, abstractmethod

TAU = 2.0 * math.pi
GOLDEN_ANGLE = 2.399963229728653


def dsin(x):
    x = x - TAU * math.floor(x / TAU + 0.5)          # nach [-pi, pi]
    if x > math.pi / 2:
        x = math.pi - x
    elif x < -math.pi / 2:
        x = -math.pi - x
    term = total = x
    for k in range(1, 10):                           # Taylor-Reihe
        term = term * (-x * x) / ((2 * k) * (2 * k + 1))
        total = total + term
    return total


def dcos(x):
    return dsin(x + math.pi / 2)


class BaseArtist(ABC):
    def __init__(self, name: str, params: dict):
        self.name = name
        self.params = params  # nur deterministische Werte

    @abstractmethod
    def step(self, canvas, tick: int) -> None:
        """Führt exakt EINEN einfachen, deterministischen Arbeitsschritt aus."""

from __future__ import annotations

import logging


logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Thread:
    """
    Базовый класс нити.
    Демонстрация инкапсуляции.
    """

    def __init__(self, name: str, frequency: float, stability: float):
        self.__name = name
        self.frequency = frequency
        self.stability = stability

    @property
    def name(self):
        return self.__name

    @property
    def frequency(self):
        return self.__frequency

    @frequency.setter
    def frequency(self, value):
        if not isinstance(value, (int, float)):
            logging.error("Frequency type error")
            raise TypeError("Frequency must be int or float")

        if not 0.1 <= value <= 999.9:
            logging.error("Invalid frequency value")
            raise ValueError("Frequency must be between 0.1 and 999.9")

        self.__frequency = value

    @property
    def stability(self):
        return self.__stability

    @stability.setter
    def stability(self, value):
        if not isinstance(value, (int, float)):
            logging.error("Stability type error")
            raise TypeError("Stability must be int or float")

        if not 0.0 <= value <= 1.0:
            logging.error("Invalid stability value")
            raise ValueError("Stability must be between 0.0 and 1.0")

        self.__stability = value

    def resonate(self, other: "Thread") -> float:
        return (
            self.frequency * self.stability +
            other.frequency * other.stability
        )

    def __add__(self, other: "Thread") -> "Thread":
        return Thread(
            name=f"{self.name}-{other.name}",
            frequency=(self.frequency + other.frequency) / 2,
            stability=(self.stability + other.stability) / 2
        )

    def __repr__(self):
        return (
            f"Thread(name={self.name}, "
            f"frequency={self.frequency}, "
            f"stability={self.stability})"
        )

    def __str__(self):
        return (
            f"{self.name} | "
            f"Frequency: {self.frequency} | "
            f"Stability: {self.stability}"
        )


class EnergyThread(Thread):

    def __init__(
        self,
        name: str,
        frequency: float,
        stability: float,
        power: float
    ):
        super().__init__(name, frequency, stability)
        self.power = power

    def resonate(self, other: "Thread") -> float:
        base = super().resonate(other)
        return base * self.power


class FormThread(Thread):

    def __init__(
        self,
        name: str,
        frequency: float,
        stability: float,
        pattern: str
    ):
        super().__init__(name, frequency, stability)
        self.pattern = pattern

    def resonate(self, other: "Thread") -> float:
        base = super().resonate(other)
        return base + len(self.pattern)


class TimeThread(Thread):

    def __init__(
        self,
        name: str,
        frequency: float,
        stability: float,
        timeline_shift: int
    ):
        super().__init__(name, frequency, stability)
        self.timeline_shift = timeline_shift

    def resonate(self, other: "Thread") -> float:
        base = super().resonate(other)
        return base - abs(self.timeline_shift)
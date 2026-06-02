from abc import ABC, abstractmethod


class Artifact(ABC):

    def __init__(self, durability: int):
        self.__durability = durability

    @property
    def durability(self):
        return self.__durability

    def reduce_durability(self, amount: int):
        self.__durability -= amount

        if self.__durability < 0:
            self.__durability = 0

    @abstractmethod
    def activate(self, thread):
        pass


class CrystalCore(Artifact):

    def __init__(self):
        super().__init__(durability=100)

    def activate(self, thread):
        self.reduce_durability(2)

        return thread.frequency * 1.5


class RuneMatrix(Artifact):

    def __init__(self, capacity=5):
        super().__init__(durability=200)

        self.capacity = capacity
        self.threads = []

    def store(self, thread):

        if len(self.threads) >= self.capacity:
            raise ValueError("RuneMatrix is full")

        self.threads.append(thread)

    def activate(self, thread=None):

        total = 0

        for item in self.threads:
            total += item.frequency * item.stability

        self.reduce_durability(1)

        return total
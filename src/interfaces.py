from typing import Protocol


class ArcaneInterface(Protocol):

    def cast(self, caster, target):
        ...

    def describe(self):
        ...
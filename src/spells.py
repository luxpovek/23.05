from abc import ABC, abstractmethod
from enum import Enum


class Rarity(Enum):
    COMMON = "common"
    RARE = "rare"
    LEGENDARY = "legendary"


class Spell(ABC):

    def __init__(self, name: str, cost: int, rarity: Rarity):
        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def cast(self, caster, target) -> str:
        pass

    @abstractmethod
    def describe(self) -> str:
        pass

    def __gt__(self, other):
        rarity_order = {
            "common": 1,
            "rare": 2,
            "legendary": 3
        }

        return (
            rarity_order[self.rarity.value] >
            rarity_order[other.rarity.value]
        )


class WeaveSpell(Spell):

    def cast(self, caster, target) -> str:
        caster.energy -= self.cost

        return (
            f"{caster.name} creates magical weave around {target}. "
            f"Energy cost: {self.cost}"
        )

    def describe(self) -> str:
        return "Creates magical connection between objects."


class CutSpell(Spell):

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: Rarity,
        severity: float
    ):
        super().__init__(name, cost, rarity)
        self.severity = severity

    def cast(self, caster, target) -> str:
        caster.energy -= self.cost

        return (
            f"{caster.name} cuts stability of {target}. "
            f"Severity: {self.severity}"
        )

    def describe(self) -> str:
        return "Reduces target stability."


class BindSpell(Spell):

    def cast(self, caster, target) -> str:
        caster.energy -= self.cost

        return (
            f"{target} is permanently bound by {caster.name}."
        )

    def describe(self) -> str:
        return "Creates permanent magical effect."


class LegendaryWeaveSpell(WeaveSpell):

    def cast(self, caster, target) -> str:
        base = super().cast(caster, target)

        return f"LEGENDARY SPELL >>> {base}"

    def describe(self) -> str:
        return "Legendary enhanced weave spell."


class CombinedSpell(Spell):

    def __init__(self, name, cost, rarity, spells):
        super().__init__(name, cost, rarity)
        self.spells = spells

    def cast(self, caster, target):
        results = []

        for spell in self.spells:
            results.append(spell.cast(caster, target))

        return "\n".join(results)

    def describe(self):
        return "Combined spell made from multiple spells."


print("MRO LegendaryWeaveSpell:")
print(LegendaryWeaveSpell.__mro__)

# Порядок поиска методов:
# LegendaryWeaveSpell
# -> WeaveSpell
# -> Spell
# -> ABC
# -> object
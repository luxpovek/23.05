import logging


logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Caster:

    def __init__(self, name: str, energy: int, artifact=None):
        self.name = name
        self.energy = energy
        self.artifact = artifact
        self.__spell_book = []

    def learn(self, spell):
        self.__spell_book.append(spell)

    def forget(self, spell_name):

        self.__spell_book = [
            spell for spell in self.__spell_book
            if spell.name != spell_name
        ]

    def cast(self, spell_name, target):

        for spell in self.__spell_book:

            if spell.name == spell_name:

                if self.energy < spell.cost:
                    logging.error(
                        f"{self.name} tried to cast spell "
                        f"without enough energy"
                    )

                    raise ValueError("Not enough energy")

                return spell.cast(self, target)

        logging.error(f"Spell {spell_name} not found")

        raise ValueError("Spell not found")

    def equip(self, artifact):

        if self.artifact is not None:
            print(
                f"WARNING: {self.name} already has artifact equipped. "
                f"Replacing artifact."
            )

        self.artifact = artifact

    def show_spells(self):

        for spell in self.__spell_book:
            print(f"- {spell.name}")

    def __len__(self):
        return len(self.__spell_book)

    def __str__(self):
        return (
            f"Caster(name={self.name}, "
            f"energy={self.energy}, "
            f"spells={len(self)})"
        )
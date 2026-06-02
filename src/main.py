from threads import (
    EnergyThread,
    FormThread,
    TimeThread
)

from spells import (
    WeaveSpell,
    CutSpell,
    BindSpell,
    LegendaryWeaveSpell,
    CombinedSpell,
    Rarity
)

from artifacts import (
    CrystalCore,
    RuneMatrix
)

from caster import Caster


def execute_all(spells, caster, target):

    print("\n=== EXECUTE ALL SPELLS ===")

    for spell in spells:
        print(spell.cast(caster, target))


def main():

    print("=== CODEX OF THREADS ===\n")

    # НИТЯРЫ

    varn = Caster("Архимаг Варн", 200)
    sel = Caster("Ученица Сел", 40)

    # НИТИ

    energy_thread = EnergyThread(
        "Energy",
        120.0,
        0.9,
        2.0
    )

    form_thread = FormThread(
        "Form",
        80.0,
        0.7,
        "Spiral"
    )

    time_thread = TimeThread(
        "Time",
        50.0,
        0.8,
        3
    )

    print("=== THREADS ===")
    print(energy_thread)
    print(form_thread)
    print(time_thread)

    # ПЕРЕГРУЗКА +

    print("\n=== THREAD MERGE ===")

    merged_thread = energy_thread + form_thread

    print(merged_thread)

    # АРТЕФАКТЫ

    print("\n=== ARTIFACTS ===")

    rune_matrix = RuneMatrix()
    crystal_core = CrystalCore()

    varn.equip(rune_matrix)
    sel.equip(crystal_core)

    # ПРОВЕРКА ПРЕДУПРЕЖДЕНИЯ

    sel.equip(RuneMatrix())

    rune_matrix.store(energy_thread)
    rune_matrix.store(form_thread)

    print(
        "RuneMatrix activation:",
        rune_matrix.activate()
    )

    print(
        "CrystalCore activation:",
        crystal_core.activate(time_thread)
    )

    # ЗАКЛИНАНИЯ

    weave = WeaveSpell(
        "Weave",
        20,
        Rarity.COMMON
    )

    cut = CutSpell(
        "Cut",
        15,
        Rarity.RARE,
        severity=0.4
    )

    bind = BindSpell(
        "Bind",
        10,
        Rarity.COMMON
    )

    legendary = LegendaryWeaveSpell(
        "Legendary Weave",
        40,
        Rarity.LEGENDARY
    )

    combined = CombinedSpell(
        "Combined",
        0,
        Rarity.LEGENDARY,
        [weave, cut, bind]
    )

    # ОБУЧЕНИЕ

    varn.learn(weave)
    varn.learn(legendary)

    sel.learn(cut)
    sel.learn(bind)

    # DUCK TYPING

    spells = [
        weave,
        cut,
        bind,
        legendary,
        combined
    ]

    # ДУЭЛЬ

    print("\n=== DUEL ===")

    print(varn.cast("Weave", "Сел"))
    print(sel.cast("Cut", "Варн"))
    print(varn.cast("Legendary Weave", "Сел"))
    print(sel.cast("Bind", "Варн"))

    # POLYMORPHISM

    execute_all(spells, varn, "Тренировочная цель")

    # СРАВНЕНИЕ ЗАКЛИНАНИЙ

    print("\n=== SPELL COMPARISON ===")

    print(
        "Legendary > Common:",
        legendary > weave
    )

    # ИТОГОВЫЙ ОТЧЁТ

    print("\n=== FINAL REPORT ===")

    print(varn)
    print(sel)

    print(
        f"{varn.name} spells count:",
        len(varn)
    )

    print(
        f"{sel.name} spells count:",
        len(sel)
    )

    print(
        "RuneMatrix durability:",
        rune_matrix.durability
    )

    print(
        "CrystalCore durability:",
        crystal_core.durability
    )


if __name__ == "__main__":
    main()
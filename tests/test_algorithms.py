from unittest.mock import patch, MagicMock

import pytest

from threads import (
    Thread,
    EnergyThread
)

from src.spells import (
    WeaveSpell,
    CutSpell,
    BindSpell,
    LegendaryWeaveSpell,
    CombinedSpell,
    Rarity
)

from src.caster import Caster

from src.artifacts import (
    CrystalCore,
    RuneMatrix
)


def test_thread_creation():

    thread = Thread("Test", 100, 0.5)

    assert thread.frequency == 100
    assert thread.stability == 0.5


def test_invalid_frequency():

    with pytest.raises(ValueError):
        Thread("Bad", -1, 0.5)


def test_invalid_stability():

    with pytest.raises(ValueError):
        Thread("Bad", 100, 2)


def test_thread_addition():

    t1 = Thread("A", 100, 0.5)
    t2 = Thread("B", 200, 0.7)

    result = t1 + t2

    assert isinstance(result, Thread)


def test_resonate():

    t1 = Thread("A", 100, 1.0)
    t2 = Thread("B", 50, 1.0)

    assert t1.resonate(t2) == 150


def test_energy_thread_resonate():

    t1 = EnergyThread("A", 100, 1.0, 2)
    t2 = Thread("B", 50, 1.0)

    assert t1.resonate(t2) == 300


def test_spell_cast():

    caster = Caster("Mage", 100)

    spell = WeaveSpell(
        "Weave",
        20,
        Rarity.COMMON
    )

    result = spell.cast(caster, "Enemy")

    assert "Enemy" in result
    assert caster.energy == 80


def test_cut_spell():

    caster = Caster("Mage", 100)

    spell = CutSpell(
        "Cut",
        10,
        Rarity.RARE,
        0.5
    )

    result = spell.cast(caster, "Enemy")

    assert "Severity" in result


def test_bind_spell():

    caster = Caster("Mage", 100)

    spell = BindSpell(
        "Bind",
        10,
        Rarity.COMMON
    )

    result = spell.cast(caster, "Enemy")

    assert "bound" in result


def test_legendary_spell():

    caster = Caster("Mage", 100)

    spell = LegendaryWeaveSpell(
        "Legend",
        20,
        Rarity.LEGENDARY
    )

    result = spell.cast(caster, "Enemy")

    assert "LEGENDARY" in result


def test_spell_comparison():

    common = WeaveSpell(
        "Common",
        10,
        Rarity.COMMON
    )

    legendary = LegendaryWeaveSpell(
        "Legend",
        10,
        Rarity.LEGENDARY
    )

    assert legendary > common


def test_combined_spell():

    caster = Caster("Mage", 100)

    s1 = WeaveSpell(
        "W",
        10,
        Rarity.COMMON
    )

    s2 = BindSpell(
        "B",
        10,
        Rarity.COMMON
    )

    combined = CombinedSpell(
        "Combo",
        0,
        Rarity.LEGENDARY,
        [s1, s2]
    )

    result = combined.cast(caster, "Enemy")

    assert "Enemy" in result


def test_caster_learn():

    caster = Caster("Mage", 100)

    spell = WeaveSpell(
        "Weave",
        10,
        Rarity.COMMON
    )

    caster.learn(spell)

    assert len(caster) == 1


def test_caster_forget():

    caster = Caster("Mage", 100)

    spell = WeaveSpell(
        "Weave",
        10,
        Rarity.COMMON
    )

    caster.learn(spell)
    caster.forget("Weave")

    assert len(caster) == 0


def test_not_enough_energy():

    caster = Caster("Mage", 5)

    spell = WeaveSpell(
        "Weave",
        20,
        Rarity.COMMON
    )

    caster.learn(spell)

    with pytest.raises(ValueError):
        caster.cast("Weave", "Enemy")


@patch("logging.error")
def test_logging(mock_log):

    with pytest.raises(ValueError):
        Thread("Bad", -1, 0.5)

    mock_log.assert_called()


def test_crystal_core():

    core = CrystalCore()

    thread = Thread("A", 100, 1)

    result = core.activate(thread)

    assert result == 150


def test_rune_matrix():

    matrix = RuneMatrix()

    thread = Thread("A", 100, 1)

    matrix.store(thread)

    result = matrix.activate()

    assert result == 100


def test_mock_activate():

    with patch(
        "src.artifacts.CrystalCore.activate"
    ) as mock_activate:

        mock_activate.return_value = 99.9

        core = CrystalCore()

        result = core.activate(None)

        assert result == 99.9

        mock_activate.assert_called_once()


def test_magic_mock():

    artifact = MagicMock()

    artifact.activate.return_value = 50

    result = artifact.activate("thread")

    assert result == 50

    artifact.activate.assert_called_once_with(
        "thread"
    )


def test_side_effect():

    artifact = MagicMock()

    artifact.activate.side_effect = RuntimeError(
        "Activation failed"
    )

    with pytest.raises(RuntimeError):
        artifact.activate("thread")
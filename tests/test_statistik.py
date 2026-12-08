"""Erste Tests für statistik.py. Ergänzen Sie weitere Tests."""

import pytest

from statistik import mittelwert


def test_mittelwert_ganze_zahlen():
    assert mittelwert([1, 2, 3, 4]) == 2.5


def test_mittelwert_leere_liste():
    with pytest.raises(ValueError):
        mittelwert([])

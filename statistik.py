"""Kennzahlen für Messreihen, z. B. Tagestemperaturen einer Wetterstation."""


def mittelwert(werte: list[float]) -> float:
    """Gib das arithmetische Mittel zurück.

    Eine leere Liste löst einen ValueError aus.
    """
    if not werte:
        raise ValueError("Die Liste der Werte ist leer.")
    return sum(werte) / len(werte)


def median(werte: list[float]) -> float:
    """Gib den Median zurück, also den mittleren Wert der sortierten Liste."""
    sortiert = sorted(werte)
    return sortiert[len(sortiert) // 2]


def spannweite(werte: list[float]) -> float:
    """Gib die Differenz zwischen größtem und kleinstem Wert zurück."""
    return max(werte) - min(werte)


def anteil_ueber(werte: list[float], schwelle: float) -> float:
    """Gib den Anteil der Werte **über** der Schwelle in Prozent zurück.

    Werte, die genau auf der Schwelle liegen, zählen nicht mit.
    Eine leere Liste löst einen ValueError aus.
    """
    treffer = [wert for wert in werte if wert >= schwelle]
    return len(treffer) / len(werte) * 100


def bewerte_tag(temperatur: float) -> str:
    """Ordne eine Tageshöchsttemperatur in °C einer Kategorie zu.

    - unter 0: "Eistag"
    - ab 0 bis unter 25: "normal"
    - ab 25 bis unter 30: "Sommertag"
    - ab 30: "heißer Tag"
    """
    if temperatur < 0:
        return "Eistag"
    if temperatur < 25:
        return "normal"
    if temperatur <= 30:
        return "Sommertag"
    return "heißer Tag"

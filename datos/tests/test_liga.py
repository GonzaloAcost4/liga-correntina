import sqlite3

import liga
from liga import cargar, goles_por_fecha


def _crear_base(partidos: list[tuple]) -> sqlite3.Connection:
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", partidos)
    return base


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_estadisticas_y_puntos():
    # Dado
    base = _crear_base([
        (1, "camba-cua", "river", 2, 1),
        (2, "river", "camba-cua", 1, 1),
    ])

    # Cuando
    resultado = liga.posiciones(base)

    # Entonces
    assert resultado == [
        ("camba-cua", 2, 1, 1, 0, 3, 2, 1, 4),
        ("river", 2, 0, 1, 1, 2, 3, -1, 1),
    ]


def test_ca2_ordena_por_puntos_dg_gf_y_equipo():
    # Dado
    base = _crear_base([
        (1, "alpha", "beta", 3, 0),
        (1, "delta", "gamma", 2, 1),
        (1, "zeta", "omega", 1, 0),
        (1, "uno", "dos", 1, 0),
    ])

    # Cuando
    equipos = [fila[0] for fila in liga.posiciones(base)]

    # Entonces
    assert equipos == ["alpha", "delta", "uno", "zeta", "gamma", "dos", "omega", "beta"]


def test_ca3_ignora_partidos_sin_jugar_o_incompletos():
    # Dado
    base = _crear_base([
        (1, "camba-cua", "river", 2, 0),
        (2, "camba-cua", "boca", None, None),
        (2, "river", "alvear", 1, None),
        (2, "mandiyu", "curupay", None, 2),
    ])

    # Cuando
    resultado = liga.posiciones(base)

    # Entonces
    assert resultado == [
        ("camba-cua", 1, 1, 0, 0, 2, 0, 2, 3),
        ("river", 1, 0, 0, 1, 0, 2, -2, 0),
    ]


def test_ca4_devuelve_lista_vacia_sin_partidos_jugados():
    # Dado
    base = _crear_base([(1, "camba-cua", "river", None, None)])

    # Cuando
    resultado = liga.posiciones(base)

    # Entonces
    assert resultado == []

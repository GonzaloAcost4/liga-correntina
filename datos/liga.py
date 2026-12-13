import csv
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).parent


def cargar(ruta_csv=RAIZ / "data" / "partidos.csv"):
    """Carga el CSV en una base SQLite en memoria."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    with open(ruta_csv, encoding="utf-8", newline="") as archivo:
        filas = [
            (
                int(f["fecha"]),
                f["local"],
                f["visitante"],
                int(f["goles_local"]) if f["goles_local"] else None,
                int(f["goles_visitante"]) if f["goles_visitante"] else None,
            )
            for f in csv.DictReader(archivo)
        ]
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def consultar(base, nombre):
    """Ejecuta sql/<nombre>.sql y devuelve las filas."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return base.execute(sql).fetchall()


def goles_por_fecha(base):
    return consultar(base, "goles_por_fecha")


def posiciones(base: sqlite3.Connection) -> list[tuple[str, int, int, int, int, int, int, int, int]]:
    """Devuelve la tabla de posiciones ordenada por puntos, diferencia y goles a favor."""
    return consultar(base, "posiciones")


if __name__ == "__main__":
    base = cargar()
    for fecha, goles in goles_por_fecha(base):
        print(f"Fecha {fecha}: {goles} goles")
    print("\nTabla de posiciones (equipo | PJ | PG | PE | PP | GF | GC | DG | Pts):")
    for fila in posiciones(base):
        equipo, pj, pg, pe, pp, gf, gc, dg, pts = fila
        print(f"{equipo:12} {pj:2} {pg:2} {pe:2} {pp:2} {gf:2} {gc:2} {dg:3} {pts:3}")

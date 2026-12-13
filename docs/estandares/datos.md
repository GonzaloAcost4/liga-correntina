# Estándares: datos/

Stack: Python, SQL (SQLite), pytest. Además de [general.md](general.md).

## Nombres

| Qué | Formato | Ejemplo |
|---|---|---|
| Módulos Python | `snake_case.py` | `liga.py` |
| Funciones y variables | `snake_case` | `goles_por_fecha` |
| Constantes | `UPPER_SNAKE_CASE` | `RAIZ` |
| Consultas SQL | `sql/<nombre_consulta>.sql` | `goles_por_fecha.sql` |
| CSV | `data/<plural>.csv` | `partidos.csv` |
| Tablas y columnas SQL | `snake_case`, plural la tabla | `partidos`, `goles_local` |
| Tests | `tests/test_<tema>.py` | `test_liga.py` |
| Funciones de test | `test_ca<N>_<frase>` | `test_ca1_suma_goles_por_fecha` |
| E2E | `tests/test_e2e.py`, `@pytest.mark.e2e` | |

## Arquitectura

```
liga.py       cargar (CSV -> SQLite) y consultar (ejecuta sql/<nombre>.sql)
sql/          una consulta por archivo
data/         CSV de ejemplo
tests/        pytest
```

- El SQL vive en `sql/`, nunca como string largo dentro de Python.
- Una función Python por consulta, que solo llama a `consultar`.
- Base SQLite en memoria; el CSV es la fuente.
- Sin pandas ni dependencias nuevas.

## SQL

- Palabras clave en MAYÚSCULA, una cláusula por línea.
- Siempre columnas explícitas; prohibido `SELECT *`.
- Siempre alias con `AS`. Parámetros con `?`, nunca concatenar strings.
- Partidos sin jugar tienen goles `NULL`: se tratan explícitamente.
- Consultas de ranking o tablas llevan `ORDER BY` determinista (criterio final por nombre o id).
- Consulta: máximo 25 líneas.

## Python

- Type hints en funciones nuevas.
- Docstring de una línea en funciones públicas.
- `pathlib.Path`, no concatenar rutas con strings.
- El bloque `if __name__ == "__main__":` puede imprimir resultados legibles en consola para prueba manual.

## Tests

- pytest. Comandos: `python -m pytest -m "not e2e"` y `python -m pytest -m e2e`.

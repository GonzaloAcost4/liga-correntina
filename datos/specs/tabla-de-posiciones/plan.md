# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
- `datos/sql/posiciones.sql` (consulta SQL) y `datos/liga.py` (función `posiciones` y salida manual).

## Enfoque
- Crear `sql/posiciones.sql` unificando filas de local y visitante con `UNION ALL` filtrando goles no nulos, y agrupar por equipo calculando estadísticas, diferencia de gol, puntos y ordenamiento.
- Agregar `posiciones(base: sqlite3.Connection) -> list[tuple]` en `liga.py` delegando en `consultar(base, "posiciones")`, e imprimir la tabla en el bloque `__main__`.

## Estándares que aplican
- SQL: palabras clave en MAYÚSCULA, una cláusula por línea, columnas explícitas, alias con `AS`, `NULL` explícito, máximo 25 líneas.
- Python: `snake_case`, type hints en funciones nuevas, docstring de 1 línea, `posiciones` solo llama a `consultar`, máximo 20 líneas por función y 150 por archivo.
- Tests: `test_ca<N>_<frase>` en `tests/test_liga.py` y `@pytest.mark.e2e` en `tests/test_e2e.py`.

## Riesgos y casos borde
- Un partido con un solo gol en `NULL` se excluye con `goles_local IS NOT NULL AND goles_visitante IS NOT NULL`.
- Sin filas válidas en `partidos`, SQLite devuelve `[]` al agrupar.

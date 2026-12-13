# Revisión: tabla-de-posiciones (`datos`)

> Revisión realizada por el subagente `revisor` con contexto limpio sobre la spec, la implementación, los tests y los estándares (`general.md` y `datos.md`).

## 1. Historias de usuario (`HU-*`)

| ID | Estado | Prueba E2E | Notas |
|---|---|---|---|
| `HU-1` | Cumplida | `test_hu1_seguidor_consulta_tabla_de_posiciones` (`datos/tests/test_e2e.py:17-25`) | Ejecuta `liga.py` con `data/partidos.csv`, verifica el encabezado `"Tabla de posiciones"` y el orden relativo `boca-unidos < alvear < curupay`. No valida las columnas numéricas impresas en consola. |

## 2. Criterios de aceptación (`CA-*`)

| ID | Estado | Test unitario (`datos/tests/test_liga.py`) | Notas |
|---|---|---|---|
| `CA-1` | Cumplido | `test_ca1_calcula_estadisticas_y_puntos` (`L21-L35`) | Verifica local/visitante, puntaje 3/1/0 y las 9 columnas `(equipo, pj, pg, pe, pp, gf, gc, dg, puntos)`. |
| `CA-2` | Cumplido | `test_ca2_ordena_por_puntos_dg_gf_y_equipo` (`L38-L51`) | Verifica desempates por `puntos DESC`, `dg DESC`, `gf DESC` y `equipo ASC` (`uno` < `zeta`, `dos` < `omega`). |
| `CA-3` | Cumplido | `test_ca3_ignora_partidos_sin_jugar_o_incompletos` (`L54-L70`) | Verifica exclusión con `(None, None)`, `(1, None)` y `(None, 2)`. |
| `CA-4` | Cumplido | `test_ca4_devuelve_lista_vacia_sin_partidos_jugados` (`L73-L81`) | Verifica retorno `[]` cuando solo hay partidos con goles en `NULL`. |

## 3. Estado de `T3` y `tasks.md`

- En `datos/specs/tabla-de-posiciones/tasks.md`, `T1` a `T5` figuran marcadas `[x]` y coinciden con los artefactos existentes (`test_liga.py`, `posiciones.sql`, `liga.py`, `test_e2e.py`, `datos/README.md` y estado `implementada` en `spec.md`).
- **Sobre `T3` antes de E2E:** `T3` está marcada `[x]` (y se solicitó y aprobó la prueba manual antes de implementar `T4`).

## 4. Cumplimiento de estándares (`general.md` y `datos.md`)

**Cumple:**
- Arquitectura (`datos.md`): SQL en `sql/posiciones.sql` (21 líneas, máx. 25), `posiciones()` en `liga.py` (`L40-L42`) solo delega en `consultar(base, "posiciones")`, SQLite en memoria y sin dependencias nuevas.
- Límites (`general.md`): funciones ≤ 20 líneas (`posiciones`: 3 líneas), ≤ 3 parámetros, anidamiento ≤ 2 niveles, `liga.py` 52 líneas (máx. 150), `test_liga.py` 81 líneas y `test_e2e.py` 25 líneas (máx. 200).
- Python (`datos.md`): type hints y docstring de 1 línea en `posiciones()`, uso de `pathlib.Path`.
- SQL (`datos.md`): palabras clave en MAYÚSCULA, columnas explícitas (sin `SELECT *`), alias con `AS`, `NULL` tratado explícitamente (`IS NOT NULL`).
- Tests: nombres `test_ca<N>_...`, `@pytest.mark.e2e` en E2E, comentarios `# Dado / # Cuando / # Entonces`, 1 E2E nuevo para la tarea.

**Desvíos / oportunidades de mejora:**
- **Lógica en test (`general.md`):** `test_ca2_ordena_por_puntos_dg_gf_y_equipo` usa una comprensión con `for` (`[fila[0] for fila in liga.posiciones(base)]` en `L48`), cuando el estándar pide "Sin lógica (`if`, `for`) dentro del test".
- **Nombres reales en datos de test (`general.md`):** `CA-1`, `CA-3` y `CA-4` usan nombres del CSV base (`river`, `boca`, `camba-cua`, `mandiyu`, `alvear`, `curupay`), mientras que `CA-2` usa inventados (`alpha`, `beta`, etc.). El estándar pide datos inventados.
- **Nombre de función (`general.md`):** `posiciones(base)` no usa forma `verbo + objeto`, aunque respeta lo definido en `spec.md` y la convención previa de `goles_por_fecha(base)`.
- **Formato SQL (`datos.md`):** en las subconsultas del `UNION ALL` (`posiciones.sql:12-16`) el `SELECT` agrupa las 3 columnas en una misma línea en lugar de separarlas (detalle menor, igual que en `goles_por_fecha.sql:1`).
- **Ancho fijo en consola (`liga.py`):** `{equipo:12}` en `liga.py:52` usa literal numérico y pierde alineación si un equipo supera 12 caracteres.

## 5. Casos borde sin test

- Base de datos vacía (0 filas en `partidos`): `CA-4` solo prueba 1 fila con goles `NULL`.
- Integración unitaria `posiciones(cargar(...))` leyendo CSV con `0-0` y campos vacíos `,,` (solo cubierto indirectamente por el E2E con `data/partidos.csv`).
- Validación de estadísticas numéricas en la salida de consola del E2E (solo verifica el orden de 3 equipos).

## 6. Código ad-hoc para tests y alcance

- No existe código agregado solo para que pase un test; `sql/posiciones.sql` implementa el cálculo general.
- No hay cambios fuera del alcance de `spec.md` (no se agregaron filtros por fecha, desempate por enfrentamiento directo ni guardado en disco).

## Comentarios para la clase
<!-- Agregá acá tus comentarios si querés antes de commitear -->

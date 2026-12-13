# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
Hoy el módulo solo consulta goles por fecha y no ofrece una tabla de posiciones del torneo a partir de `data/partidos.csv`.

## Decisiones
- Función `posiciones(base)` en `liga.py` que ejecuta `sql/posiciones.sql`.
- Puntaje: 3 por victoria, 1 por empate, 0 por derrota.
- Columnas por fila: `equipo, pj, pg, pe, pp, gf, gc, dg, puntos`.
- Ordenamiento: `puntos DESC, dg DESC, gf DESC, equipo ASC`.
- Partidos con `goles_local` o `goles_visitante` en `NULL` se excluyen; sin partidos jugados devuelve `[]`.
- `python liga.py` imprime la tabla de posiciones en consola.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | seguidor de la liga | consultar la tabla de posiciones | ver puntaje, estadísticas y orden de los equipos |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | partidos jugados de local y visitante | llamo a `posiciones(base)` | devuelve `(equipo, pj, pg, pe, pp, gf, gc, dg, puntos)` con puntaje 3/1/0 |
| CA-2 | HU-1 | equipos empatados en puntos o diferencia | llamo a `posiciones(base)` | ordena por `puntos DESC, dg DESC, gf DESC, equipo ASC` |
| CA-3 | HU-1 | partidos con `goles_local` o `goles_visitante` en `NULL` | llamo a `posiciones(base)` | los ignora sin alterar los acumulados |
| CA-4 | HU-1 | una base sin partidos jugados | llamo a `posiciones(base)` | devuelve `[]` |

## Fuera de alcance
- Filtros por fecha, desempate por enfrentamiento directo y guardado en disco.

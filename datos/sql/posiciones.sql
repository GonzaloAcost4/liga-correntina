SELECT
    equipo,
    COUNT(equipo) AS pj,
    SUM(CASE WHEN gf > gc THEN 1 ELSE 0 END) AS pg,
    SUM(CASE WHEN gf = gc THEN 1 ELSE 0 END) AS pe,
    SUM(CASE WHEN gf < gc THEN 1 ELSE 0 END) AS pp,
    SUM(gf) AS gf,
    SUM(gc) AS gc,
    SUM(gf - gc) AS dg,
    SUM(CASE WHEN gf > gc THEN 3 WHEN gf = gc THEN 1 ELSE 0 END) AS puntos
FROM (
    SELECT local AS equipo, goles_local AS gf, goles_visitante AS gc
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
    UNION ALL
    SELECT visitante AS equipo, goles_visitante AS gf, goles_local AS gc
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
) AS resultados
GROUP BY equipo
ORDER BY puntos DESC, dg DESC, gf DESC, equipo ASC;

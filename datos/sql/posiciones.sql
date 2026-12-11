WITH local AS (
    SELECT
        local AS equipo,
        COUNT(*) AS pj,
        SUM(CASE WHEN goles_local > goles_visitante THEN 1 ELSE 0 END) AS pg,
        SUM(CASE WHEN goles_local = goles_visitante THEN 1 ELSE 0 END) AS pe,
        SUM(CASE WHEN goles_local < goles_visitante THEN 1 ELSE 0 END) AS pp,
        SUM(goles_local) AS gf,
        SUM(goles_visitante) AS gc
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
    GROUP BY local
),
visitante AS (
    SELECT
        visitante AS equipo,
        COUNT(*) AS pj,
        SUM(CASE WHEN goles_visitante > goles_local THEN 1 ELSE 0 END) AS pg,
        SUM(CASE WHEN goles_visitante = goles_local THEN 1 ELSE 0 END) AS pe,
        SUM(CASE WHEN goles_visitante < goles_local THEN 1 ELSE 0 END) AS pp,
        SUM(goles_visitante) AS gf,
        SUM(goles_local) AS gc
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
    GROUP BY visitante
),
suma AS (
    SELECT equipo,
           SUM(pj) AS pj,
           SUM(pg) AS pg,
           SUM(pe) AS pe,
           SUM(pp) AS pp,
           SUM(gf) AS gf,
           SUM(gc) AS gc,
           SUM(gf - gc) AS dg,
           SUM(pg * 3 + pe) AS pts
    FROM (
        SELECT * FROM local
        UNION ALL
        SELECT * FROM visitante
    )
    GROUP BY equipo
),
ordenado AS (
    SELECT
        equipo,
        pj, pg, pe, pp, gf, gc, dg, pts,
        ROW_NUMBER() OVER (ORDER BY pts DESC, dg DESC, gf DESC, equipo ASC) AS pos
    FROM suma
)
SELECT pos AS posicion, equipo, pj, pg, pe, pp, gf, gc, dg, pts
FROM ordenado
ORDER BY posicion;
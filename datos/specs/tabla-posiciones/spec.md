# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
Obtener la tabla de posiciones del torneo a partir de los partidos jugados, calculando puntos, goles y diferencia de goles por equipo.

## Decisiones
- Columnas: posición, equipo, PJ, PG, PE, PP, GF, GC, DG, pts
- Puntos: victoria=3, empate=1, derrota=0 (estándar FIFA)
- Partidos sin jugar (goles NULL) se ignoran para todos los contadores
- Ordenación: pts desc, DG desc, GF desc, equipo asc
- Función en liga.py: `tabla_posiciones(base)`
- Empate en todos los criterios: misma posición (compartida)
- E2E: una prueba que imprima la tabla completa al correr `python liga.py`, una línea por equipo con tabuladores

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | usuario | ver la tabla de posiciones completa | saber cómo va cada equipo en el torneo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | partidos con resultados variados | consulto la tabla | cada equipo tiene PJ, PG, PE, PP, GF, GC, DG, pts correctos |
| CA-2 | HU-1 | partidos sin jugar (goles NULL) | consulto la tabla | esos partidos no cuentan en PJ, PG, PE, PP, GF, GC, DG, pts |
| CA-3 | HU-1 | equipos con mismos puntos | consulto la tabla | se ordenan por DG desc, luego GF desc, luego nombre asc |
| CA-4 | HU-1 | equipos empatados en todo | consulto la tabla | comparten la misma posición |

## Fuera de alcance
- Partidos de ida/vuelta separados
- Desempates por enfrentamiento directo
- Partidos pendientes reprogramados
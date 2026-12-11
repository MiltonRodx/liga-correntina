# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
- `sql/posiciones.sql` — consulta SQL para la tabla de posiciones
- `liga.py` — función `tabla_posiciones(base)` que llama a la consulta

## Enfoque
1. Crear `sql/posiciones.sql` con una consulta que una los partidos como local y visitante para cada equipo, calcule PG/PE/PP/GF/GC/DG/pts y ordene según criterios.
2. Usar CTEs: uno para estadísticas como local, otro como visitante, unir y agregar.
3. En `liga.py`, agregar `tabla_posiciones(base)` que llama a `consultar(base, "posiciones")`.
4. En `if __name__ == "__main__"`, imprimir la tabla formateada con tabuladores.

## Estándares que aplican
- SQL: palabras clave en MAYÚSCULA, columnas explícitas, alias con AS, parámetros con ?, sin SELECT *, máx 25 líneas
- Python: type hints, docstring una línea, pathlib.Path, snake_case
- Límites: función ≤20 líneas, archivo ≤150 líneas, anidamiento ≤2
- Tests: un test por CA, nombre `test_ca<N>_<frase>`, estructura Dado/Cuando/Entonces

## Riesgos y casos borde
- Partidos sin jugar (goles NULL): WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
- Manejo de empates en posición: usar window function ROW_NUMBER() OVER (ORDER BY ...) pero ajustar para posiciones compartidas
- Equipos que solo juegan de local o solo de visitante: UNION ALL cubre ambos
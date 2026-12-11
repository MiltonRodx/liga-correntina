# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

**Implementado:**
- `sql/posiciones.sql`: consulta con CTEs (local, visitante, suma, ordenado) que calcula PJ, PG, PE, PP, GF, GC, DG, pts por equipo
- `liga.py`: función `tabla_posiciones(base)` que ejecuta la consulta
- Tests unitarios: CA-1 a CA-4 (cálculo stats, ignora sin jugar, orden, empate posición)
- E2E: `test_e2e_hu1_tabla_posiciones_completa`

Probar a mano: `python liga.py` (imprime goles por fecha y tabla completa con tabuladores)

Tests unitarios: `python -m pytest -m "not e2e"`
Tests E2E: `python -m pytest -m e2e`

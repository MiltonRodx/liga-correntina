# Revisión: Tabla de posiciones (módulo datos)

## Resumen
Implementada la tabla de posiciones del torneo según spec aprobada.

## Archivos creados/modificados
- `datos/sql/posiciones.sql` — consulta SQL con CTEs (local, visitante, suma, ordenado)
- `datos/liga.py` — función `tabla_posiciones(base)` + impresión en main
- `datos/tests/test_liga.py` — 4 tests unitarios (CA-1 a CA-4) + 1 E2E (HU-1)
- `datos/README.md` — documentación de uso y comandos de test
- `datos/specs/tabla-posiciones/spec.md` — estado → implementada
- `datos/specs/tabla-posiciones/tasks.md` — todas las tareas marcadas [x]

## Criterios de aceptación (pasan)
- **CA-1**: Cada equipo tiene PJ, PG, PE, PP, GF, GC, DG, pts correctos
- **CA-2**: Partidos sin jugar (goles NULL) no cuentan en ningún contador
- **CA-3**: Orden por pts desc, DG desc, GF desc, nombre asc
- **CA-4**: Empate en todo → misma posición

## Historia de usuario (pasa)
- **HU-1**: Usuario ve la tabla de posiciones completa (E2E)

## Verificación
```bash
cd datos
python -m pytest -m "not e2e" -v  # 5 passed
python -m pytest -m e2e -v        # 2 passed
python liga.py                    # imprime tabla completa
```
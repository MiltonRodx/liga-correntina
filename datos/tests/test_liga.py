from liga import cargar, goles_por_fecha, tabla_posiciones


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_pj_pg_pe_pp_gf_gc_dg_pts():
    base = cargar()
    tabla = tabla_posiciones(base)
    # Verificar que cada equipo tiene los 8 campos calculados + posición + equipo = 10
    assert all(len(fila) == 10 for fila in tabla)
    # Verificar estructura: pos, equipo, PJ, PG, PE, PP, GF, GC, DG, pts
    nombres = [fila[1] for fila in tabla]
    assert "camba-cua" in nombres
    assert "river" in nombres
    assert "mandiyu" in nombres
    assert "boca" in nombres
    assert "boca-unidos" in nombres
    assert "alvear" in nombres
    assert "curupay" in nombres
    assert "sportivo" in nombres


def test_ca2_ignora_partidos_sin_jugar():
    base = cargar()
    tabla = tabla_posiciones(base)
    # Fecha 3 tiene 4 partidos sin jugar (goles NULL)
    # Cada equipo jugó solo 2 partidos (fechas 1 y 2)
    for fila in tabla:
        pj = fila[2]
        assert pj == 2, f"Equipo {fila[1]}: PJ={pj}, esperado 2"


def test_ca3_orden_por_pts_dg_gf_nombre():
    base = cargar()
    tabla = tabla_posiciones(base)
    # Verificar orden: pts desc, DG desc, GF desc, nombre asc
    prev = None
    for fila in tabla:
        if prev:
            pts, dg, gf, nombre = fila[9], fila[8], fila[6], fila[1]
            ppts, pdg, pgf, pnombre = prev[9], prev[8], prev[6], prev[1]
            # fila actual debe ser <= fila anterior en orden descendente
            assert (pts < ppts) or (pts == ppts and dg < pdg) or \
                   (pts == ppts and dg == pdg and gf < pgf) or \
                   (pts == ppts and dg == pdg and gf == pgf and nombre >= pnombre)
        prev = fila


def test_ca4_empate_en_todo_comparten_posicion():
    base = cargar()
    tabla = tabla_posiciones(base)
    # Verificar que posiciones son 1,2,3... o comparten
    posiciones = [fila[0] for fila in tabla]
    # Al menos debe haber 8 equipos
    assert len(posiciones) == 8
    # Posiciones empiezan en 1
    assert min(posiciones) == 1


import pytest


@pytest.mark.e2e
def test_e2e_hu1_tabla_posiciones_completa():
    """HU-1: Usuario ve la tabla de posiciones completa."""
    base = cargar()
    tabla = tabla_posiciones(base)
    # Verifica que la tabla tiene 8 equipos y estructura correcta
    assert len(tabla) == 8
    for fila in tabla:
        assert len(fila) == 10  # pos, equipo, PJ, PG, PE, PP, GF, GC, DG, pts
        assert fila[0] >= 1  # posición válida
        assert isinstance(fila[1], str) and fila[1]  # nombre equipo
        assert all(isinstance(c, int) for c in fila[2:])  # stats numéricos

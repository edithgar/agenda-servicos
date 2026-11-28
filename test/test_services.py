from datetime import datetime

from app.services import horarios_se_sobrepoem


def test_horarios_sobrepostos_causam_conflito():
    assert horarios_se_sobrepoem(
        datetime(2026, 11, 20, 9, 0), datetime(2026, 11, 20, 10, 0),
        datetime(2026, 11, 20, 9, 30), datetime(2026, 11, 20, 10, 30),
    ) is True


def test_horarios_encostados_nao_causam_conflito():
    assert horarios_se_sobrepoem(
        datetime(2026, 11, 20, 9, 0), datetime(2026, 11, 20, 10, 0),
        datetime(2026, 11, 20, 10, 0), datetime(2026, 11, 20, 11, 0),
    ) is False


def test_horario_que_invade_o_inicio_causa_conflito():
    assert horarios_se_sobrepoem(
        datetime(2026, 11, 20, 9, 0), datetime(2026, 11, 20, 10, 0),
        datetime(2026, 11, 20, 8, 30), datetime(2026, 11, 20, 9, 15),
    ) is True
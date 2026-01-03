from uuid import uuid4
from datetime import datetime
from src.dominio.entidades import Consulta

def test_deve_detectar_conflito_mesmo_medico_horario_sobreposto():
    # Cenário: Medico bla bla
    medico_id = uuid4()
    
    # Consulta 01; Dia 01/01 às 14:00 (vai até 15:00)
    c1 = Consulta(
        id=uuid4(),
        medico_id=medico_id,
        paciente_nome="Ana",
        data_hora=datetime(2026, 1, 1, 14, 0),
        duracao_minutos=60
    )

    # Consulta 02; Dia 01/01 às 14:30 (começa antes da consulta 1 acabar!)
    c2 = Consulta(
        id=uuid4(),
        medico_id=medico_id, # Mesmo médico
        paciente_nome="Bobel",
        data_hora=datetime(2026, 1, 1, 14, 30),
        duracao_minutos=60
    )

    # Ação & Verificação
    assert c1.tem_conflito(c2) is True
    assert c2.tem_conflito(c1) is True

def test_nao_deve_ter_conflito_horarios_diferentes():
    medico_id = uuid4()
    
    # C1: 14:00 às 15:00
    c1 = Consulta(
        id=uuid4(),
        medico_id=medico_id,
        paciente_nome="Ana",
        data_hora=datetime(2026, 1, 1, 14, 0)
    )

    # C2: 15:00 às 16:00 (Começa exatamente quando a outra termina)
    c2 = Consulta(
        id=uuid4(),
        medico_id=medico_id,
        paciente_nome="Bobel",
        data_hora=datetime(2026, 1, 1, 15, 0)
    )

    assert c1.tem_conflito(c2) is False

def test_nao_deve_ter_conflito_medicos_diferentes():
    # Horários iguais, mas médicos diferentes
    data = datetime(2026, 1, 1, 14, 0)
    
    c1 = Consulta(uuid4(), uuid4(), "Ana", data)
    c2 = Consulta(uuid4(), uuid4(), "Bobel", data)

    assert c1.tem_conflito(c2) is False
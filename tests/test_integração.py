from src.app.fachada import Fachada

def test_fluxo_agendamento_com_sucesso():
    app = Fachada()
    
    # Cadastra médico
    res_medico = app.cadastrar_medico("Dr. House", "Diagnostico")
    assert "Sucesso" in res_medico
    
    # Agendar consulta
    res_consulta = app.agendar_consulta("Dr. House", "Wilson", "05/01/2026", "10:00")
    assert "Sucesso" in res_consulta

def test_deve_avisar_erro_se_medico_nao_existe():
    app = Fachada()
    # Tenta agendar sem cadastrar médico antes
    res = app.agendar_consulta("Dr. Fantasma", "Paciente", "01/01/2026", "10:00")
    assert "Erro" in res
    assert "não encontrado" in res

def test_deve_avisar_erro_data_invalida():
    app = Fachada()
    app.cadastrar_medico("Dr. Strange", "Mago")
    
    # Data mal formatada (ano com 2 digitos, texto errado ou Similar).
    res = app.agendar_consulta("Dr. Strange", "Paciente", "amanhã", "10h")
    assert "Erro" in res
    assert "Formato inválido" in res
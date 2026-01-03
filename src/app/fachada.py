from uuid import uuid4
from datetime import datetime
from src.dominio.entidades import Medico, Consulta
from src.infra.repositorio_memoria import RepositorioMemoria

class Fachada:
    def __init__(self):
        # A Fachada cria o repositório para usar
        self.repo = RepositorioMemoria()

    def cadastrar_medico(self, nome: str, especialidade: str) -> str:
        if not nome or not especialidade:
            return "Erro: Nome e especialidade são obrigatórios."
        
        if self.repo.buscar_medico_por_nome(nome):
            return f"Erro: Médico '{nome}' já cadastrado."

        medico = Medico(id=uuid4(), nome=nome, especialidade=especialidade)
        self.repo.salvar_medico(medico)
        return f"Sucesso: Médico '{nome}' cadastrado."

    def agendar_consulta(self, nome_medico: str, nome_paciente: str, data_str: str, hora_str: str) -> str:
        
        # "Busca" o médico
        medico = self.repo.buscar_medico_por_nome(nome_medico)
        if not medico:
            return "Erro: Médico não encontrado."
        
        # Converte as str de data/hora para objeto datetime
        try:
            dt_str = f"{data_str} {hora_str}"
            data_hora = datetime.strptime(dt_str, "%d/%m/%Y %H:%M")
        except ValueError:
            return "Erro: Formato inválido. Use DD/MM/AAAA para data e HH:MM para hora."

        nova_consulta = Consulta(
            id=uuid4(),
            medico_id=medico.id,
            paciente_nome=nome_paciente,
            data_hora=data_hora
        )

        # Verifica se existe conflitoss
        consultas_existentes = self.repo.listar_consultas_por_medico(medico.id)
        
        for agendada in consultas_existentes:
            if nova_consulta.tem_conflito(agendada):
                return f"Erro: Médico ocupado neste horário (conflito com agendamento das {agendada.data_hora})."

        # É pra salvar se estiver tudo show
        self.repo.salvar_consulta(nova_consulta)
        return "Sucesso. Consulta agendada!"
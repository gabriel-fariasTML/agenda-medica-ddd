from typing import List, Optional
from uuid import UUID
from src.dominio.entidades import Consulta, Medico
from src.dominio.repositorios import RepositorioAgendamento

class RepositorioMemoria(RepositorioAgendamento):
    def __init__(self):
        # Nossos "database" são apenas listas
        self.medicos: List[Medico] = []
        self.consultas: List[Consulta] = []

    def salvar_medico(self, medico: Medico) -> None:
        self.medicos.append(medico)

    def buscar_medico_por_nome(self, nome: str) -> Optional[Medico]:
        # Busca indiferente a maiúsculas/minúsculas
        for m in self.medicos:
            if m.nome.lower() == nome.lower():
                return m
        return None

    def salvar_consulta(self, consulta: Consulta) -> None:
        self.consultas.append(consulta)

    def listar_consultas_por_medico(self, medico_id: UUID) -> List[Consulta]:
        return [c for c in self.consultas if c.medico_id == medico_id]
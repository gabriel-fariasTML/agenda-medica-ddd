from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from src.dominio.entidades import Consulta, Medico

class RepositorioAgendamento(ABC):
    
    @abstractmethod
    def salvar_medico(self, medico: Medico) -> None:
        pass

    @abstractmethod
    def buscar_medico_por_nome(self, nome: str) -> Optional[Medico]:
        pass

    @abstractmethod
    def salvar_consulta(self, consulta: Consulta) -> None:
        pass

    @abstractmethod
    def listar_consultas_por_medico(self, medico_id: UUID) -> List[Consulta]:
        pass
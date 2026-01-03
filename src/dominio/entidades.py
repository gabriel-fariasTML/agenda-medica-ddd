from dataclasses import dataclass
from datetime import datetime, timedelta
from uuid import UUID   

@dataclass
class Medico:
    id: UUID
    nome: str
    especialidade: str

@dataclass
class Consulta:
    id: UUID
    medico_id: UUID
    paciente_nome: str
    data_hora: datetime
    duracao_minutos: int = 60

    @property
    def data_hora_fim(self) -> datetime:
        # Estime o horário que vai terminar a consulta, baseado no tempo
        return self.data_hora + timedelta(minutes=self.duracao_minutos)

    def tem_conflito(self, outra: 'Consulta') -> bool:
       
        # Verifica se o horário desta consulta sobrepõe o da outra.
        if self.medico_id != outra.medico_id:
            return False
        
        # Intersecção de intervalos de tempo
        inicio_a = self.data_hora
        fim_a = self.data_hora_fim
        inicio_b = outra.data_hora
        fim_b = outra.data_hora_fim

        # Retorna "verdadeiro" se houver sobreposição
        return max(inicio_a, inicio_b) < min(fim_a, fim_b)
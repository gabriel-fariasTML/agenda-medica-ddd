from uuid import uuid4
from src.dominio.entidades import Medico
from src.infra.repositorio_memoria import RepositorioMemoria

def test_deve_salvar_e_buscar_medico():
    repo = RepositorioMemoria()
    
    # Cria médico
    medico = Medico(id=uuid4(), nome="Dr. Estranho", especialidade="Cirurgia")
    
    # Salva
    repo.salvar_medico(medico)
    
    # Busca
    buscado = repo.buscar_medico_por_nome("Dr. Estranho")
    
    assert buscado is not None
    assert buscado.nome == "Dr. Estranho"
    assert buscado.especialidade == "Cirurgia"

def test_busca_deve_ignorar_maiusculas_minusculas():
    repo = RepositorioMemoria()
    repo.salvar_medico(Medico(uuid4(), "Dr. House", "Diagnostico"))

    # Busca com letra minúscula
    buscado = repo.buscar_medico_por_nome("Dr. house")
    
    assert buscado is not None
    assert buscado.nome == "Dr. House"
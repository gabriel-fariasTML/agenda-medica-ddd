# Trabalho: Agenda Médica (DDD)

## Como foi feito
Este projeto consiste em uma aplicação de Agenda Médica, feita no Python. O foco foi aplicar os conceitos de DDD, focando na separação de responsabilidades entre as camadas e na implementação de regras, sem dependência de frameworks externos.

## Integrantes
    João Gabriel Farias Dias - 583064

## 1- Camada de Domínio (`src/dominio/`)
    Utilizamos `@dataclass` para criar as entidades (`Medico`, `Consulta`) de forma mais "de boa".A lógica de validação de conflitos (`tem_conflito`) foi encapsulada dentro da própria entidade `Consulta`. Isso garante que a regra pertença ao objeto e não fique espalhada pelo código. Criamos interfaces (`RepositorioAgendamento`) para inverter a dependência: o domínio define o contrato, e a infraestrutura obedece.

## 2- Camada de Infraestrutura (`src/infra/`)
    Implementamos um repositório em memória (`RepositorioMemoria`) usando listas (`list`) do Python, conforme solicitado nos requisitos. Esta implementa a interface definida no domínio, garantindo que podemos trocar no futuro (ex: SQL) sem tocar nas regras de negócio.

## 3- Camada de Aplicação (`src/app/`)
    Criamos uma classe `Fachada`. Ela é responsável por receber os dados brutos, converter para objetos de valor (como `datetime`), validar erros básicos e "chamar" o domínio. Também trata as exceções.

## 4- Interface do Usuário (`src/ui/` e `main.py`)
    Interface via linha de comando, simples e direta. O `main.py` contém um "while True" (loop infinito) para manter o programa rodando até o usuário decidir sair. A UI não conhece o domínio nem o banco de dados; ela conhece apenas a `Fachada`.
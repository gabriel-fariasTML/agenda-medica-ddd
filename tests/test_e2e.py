from src.main import main

def test_simulacao_menu_completo(capsys, monkeypatch):

    # Simula um usuário fazendo o seguinte:
    # 1 Escolhe opção de Cadastrar Médico
    # 2 Digita "Dr. Who" e "Tempo"
    # 3 Escolhe opção de Sair
    
    # Aqui será definido as "entradas falsas" que o sistema vai receber em ordem
    entradas = iter([
        "1",          # Cadastrar Médico
        "Dr. Who",    # Nome
        "Tempo",      # Especialidade
        "0"           # Sair
    ])
    
    # Substitui a função input real pela nossa lista de entradas
    monkeypatch.setattr('builtins.input', lambda _: next(entradas))

    # Executa o main (ele vai ler nossas entradas falsas e não vai travar)
    main()

    # Captura tudo o que foi "printado" na tela
    captured = capsys.readouterr()
    saida = captured.out

    # Verificações (Asserts)
    assert "=== SISTEMA DE AGENDA MÉDICA ===" in saida
    assert "Sucesso: Médico 'Dr. Who' cadastrado." in saida
    assert "Saindo." in saida
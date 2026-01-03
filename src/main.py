import sys
import os

# Assegura que o Python encontre a pasta src 
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.app.fachada import Fachada

def main():
    fachada = Fachada()
    
    while True:
        print("\n=== SISTEMA DE AGENDA MÉDICA ===")
        print("1. Cadastrar Médico")
        print("2. Agendar Consulta")
        print("0. Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            print("\n--- Novo Médico ---")
            nome = input("Nome: ")
            esp = input("Especialidade: ")
            print(fachada.cadastrar_medico(nome, esp))

        elif opcao == "2":
            print("\n--- Nova Consulta ---")
            medico = input("Nome do Médico: ")
            paciente = input("Nome do Paciente: ")
            data = input("Data (DD/MM/AAAA): ")
            hora = input("Hora (HH:MM): ")
            print(fachada.agendar_consulta(medico, paciente, data, hora))

        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()

consultas = []


def cadastrar_consulta():

    print("\n===== CADASTRO DE CONSULTA =====")

    paciente = input("Nome do paciente: ")
    telefone = input("Telefone: ")
    medico = input("Nome do médico: ")
    especialidade = input("Especialidade: ")
    data = input("Data da consulta: ")
    horario = input("Horário da consulta: ")

    consulta = {
        "id": len(consultas) + 1,
        "paciente": paciente,
        "telefone": telefone,
        "medico": medico,
        "especialidade": especialidade,
        "data": data,
        "horario": horario,
        "status": "Agendada"
    }

    consultas.append(consulta)

    print("\nConsulta cadastrada com sucesso!")
    print(f"ID da consulta: {consulta['id']}")


while True:

    print("\n===== AGENDA CLÍNICA =====")
    print("1 - Cadastrar consulta")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_consulta()

    elif opcao == "0":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida!")

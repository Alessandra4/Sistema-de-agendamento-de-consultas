# Lista que armazenará as consultas
import json
from datetime import datetime

# Carregando as consultas salvas
with open("banco_dados.json", "r", encoding="utf-8") as arquivo:
    consultas = json.load(arquivo)

# Função para salvar as consultas
def salvar_consultas():
    with open("banco_dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(consultas, arquivo, indent=4, ensure_ascii=False)

# Função para cadastrar uma consulta
def cadastrar_consulta():
    print("\n===== CADASTRO DE CONSULTA =====")

    # Recebendo as informações
    paciente = input("Nome do paciente: ").strip()
    telefone = input("Telefone: ").strip()
    medico = input("Nome do médico: ").strip()
    especialidade = input("Especialidade: ").strip()
    data = input("Data da consulta: ").strip()
    horario = input("Horário da consulta: ").strip()

    # Verificando se existem campos vazios
    if not paciente or not telefone or not medico or not especialidade or not data or not horario:
      print("\nErro: Todos os campos devem ser preenchidos!")
      return

    # Verificando o telefone
    telefone_limpo = telefone.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")

    if not telefone_limpo.isdigit() or len(telefone_limpo) not in [10, 11]:
        print("\nTelefone inválido! Digite um telefone com DDD.")
        return

    # Verificando a data
    try:
        data_consulta = datetime.strptime(data, "%d/%m/%Y").date()

        if data_consulta < datetime.today().date():
            print("\nData inválida! Não é possível agendar para uma data passada.")
            return

    except ValueError:
        print("\nData inválida! Digite no formato DD/MM/AAAA.")
        return
    
    # Verificando o horário
    try:
        horario_consulta = datetime.strptime(horario, "%H:%M")

    except ValueError:
        print("\nHorário inválido! Digite no formato HH:MM.")
        return
    
    # Verificando se o médico já possui consulta nesse horário
    for consulta in consultas:
        if (consulta["medico"].lower() == medico.lower()
            and consulta["data"] == data
            and consulta["horario"] == horario
            and consulta["status"] == "Agendada"):

            print("\nEsse médico já possui uma consulta nesse horário!")
            return

    # Gerando o ID
    if len(consultas) == 0:
        novo_id = 1
    else:
        novo_id = max(consulta["id"] for consulta in consultas) + 1
       
# Organizando as informações em um dicionário
    consulta = {
        "id": novo_id,
        "paciente": paciente,
        "telefone": telefone,
        "medico": medico,
        "especialidade": especialidade,
        "data": data,
        "horario": horario,
        "status": "Agendada"
    }
    consultas.append(consulta)      
    salvar_consultas()

    print("\nConsulta cadastrada com sucesso!")
    print(f"ID da consulta: {consulta['id']}")


# Função para listar as consultas
def listar_consultas():
    print("\n===== CONSULTAS CADASTRADAS =====")

    if len(consultas) == 0:
        print("Nenhuma consulta cadastrada.")

    else:
        for consulta in consultas:
            print("------------------------------")
            print(f"ID: {consulta['id']}")
            print(f"Paciente: {consulta['paciente']}")
            print(f"Telefone: {consulta['telefone']}")
            print(f"Médico: {consulta['medico']}")
            print(f"Especialidade: {consulta['especialidade']}")
            print(f"Data: {consulta['data']}")
            print(f"Horário: {consulta['horario']}")
            print(f"Status: {consulta['status']}")

        print("------------------------------")

# Função para buscar uma consulta pelo ID
def buscar_consulta():
    print("\n===== BUSCAR CONSULTA =====")
    print("1 - Buscar por ID")
    print("2 - Buscar por nome do paciente")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        id_busca = input("Digite o ID da consulta: ")

        if not id_busca.isdigit():
            print("\nID inválido! Digite apenas números.")
            return

        for consulta in consultas:
            if consulta["id"] == int(id_busca):
                print("\nConsulta encontrada!")
                print(f"ID: {consulta['id']}")
                print(f"Paciente: {consulta['paciente']}")
                print(f"Telefone: {consulta['telefone']}")
                print(f"Médico: {consulta['medico']}")
                print(f"Especialidade: {consulta['especialidade']}")
                print(f"Data: {consulta['data']}")
                print(f"Horário: {consulta['horario']}")
                print(f"Status: {consulta['status']}")
                return

        print("\nConsulta não encontrada!")

    elif opcao == "2":
        nome_busca = input("Digite o nome do paciente: ").strip().lower()

        encontrou = False

        for consulta in consultas:
            if nome_busca in consulta["paciente"].lower():
                print("\nConsulta encontrada!")
                print(f"ID: {consulta['id']}")
                print(f"Paciente: {consulta['paciente']}")
                print(f"Telefone: {consulta['telefone']}")
                print(f"Médico: {consulta['medico']}")
                print(f"Especialidade: {consulta['especialidade']}")
                print(f"Data: {consulta['data']}")
                print(f"Horário: {consulta['horario']}")
                print(f"Status: {consulta['status']}")
                encontrou = True

        if not encontrou:
            print("\nNenhuma consulta encontrada para esse paciente!")

    else:
        print("\nOpção inválida!")


# Função para atualizar uma consulta
def atualizar_consulta():
    print("\n===== ATUALIZAR CONSULTA =====")

    id_busca = input("Digite o ID da consulta que deseja atualizar: ")

    if not id_busca.isdigit():
        print("\nID inválido! Digite apenas números.")
        return

    for consulta in consultas:

        if consulta["id"] == int(id_busca):

            print("\nConsulta encontrada!")
            print("Pressione ENTER para manter a informação atual.")

            paciente = input(f"Nome do paciente ({consulta['paciente']}): ").strip()
            telefone = input(f"Telefone ({consulta['telefone']}): ").strip()
            medico = input(f"Médico ({consulta['medico']}): ").strip()
            especialidade = input(f"Especialidade ({consulta['especialidade']}): ").strip()
            data = input(f"Data ({consulta['data']}): ").strip()
            horario = input(f"Horário ({consulta['horario']}): ").strip()

            # Mantendo os dados antigos quando ENTER for pressionado
            if not paciente:
                paciente = consulta["paciente"]

            if not telefone:
                telefone = consulta["telefone"]

            if not medico:
                medico = consulta["medico"]

            if not especialidade:
                especialidade = consulta["especialidade"]

            if not data:
                data = consulta["data"]

            if not horario:
                horario = consulta["horario"]

            # Validando o telefone
            telefone_limpo = telefone.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")

            if not telefone_limpo.isdigit() or len(telefone_limpo) not in [10, 11]:
                print("\nTelefone inválido!")
                return

            # Validando a data
            try:
                data_consulta = datetime.strptime(data, "%d/%m/%Y").date()

                if data_consulta < datetime.today().date():
                    print("\nNão é possível atualizar para uma data passada!")
                    return

            except ValueError:
                print("\nData inválida! Use DD/MM/AAAA.")
                return

            # Validando o horário
            try:
                datetime.strptime(horario, "%H:%M")

            except ValueError:
                print("\nHorário inválido! Use HH:MM.")
                return

            # Verificando conflitos de horário
            for outra_consulta in consultas:
                if outra_consulta["id"] != consulta["id"]:
                    if (outra_consulta["medico"].lower() == medico.lower()
                        and outra_consulta["data"] == data
                        and outra_consulta["horario"] == horario
                        and outra_consulta["status"] == "Agendada"):

                        print("\nEsse médico já possui uma consulta nesse horário!")
                        return

            # Atualizando as informações
            consulta["paciente"] = paciente
            consulta["telefone"] = telefone
            consulta["medico"] = medico
            consulta["especialidade"] = especialidade
            consulta["data"] = data
            consulta["horario"] = horario

            salvar_consultas()

            print("\nConsulta atualizada com sucesso!")
            return

    print("\nConsulta não encontrada!")

# Função para excluir uma consulta
def excluir_consulta():
    print("\n===== EXCLUIR CONSULTA =====")

    id_busca = input("Digite o ID da consulta que deseja excluir: ")

    if not id_busca.isdigit():
        print("\nID inválido! Digite apenas números.")
        return

    for consulta in consultas:

        if consulta["id"] == int(id_busca):

            print("\nConsulta encontrada!")
            print(f"Paciente: {consulta['paciente']}")
            print(f"Médico: {consulta['medico']}")
            print(f"Data: {consulta['data']}")
            print(f"Horário: {consulta['horario']}")

            confirmacao = input(
                "\nTem certeza que deseja excluir esta consulta? (s/n): "
            )

            if confirmacao.lower() == "s":
                consultas.remove(consulta)
                salvar_consultas()
                print("\nConsulta excluída com sucesso!")

            else:
                print("\nExclusão cancelada!")

            return

    print("\nConsulta não encontrada!")

# Função para cancelar uma consulta
def cancelar_consulta():
    print("\n===== CANCELAR CONSULTA =====")

    id_busca = input("Digite o ID da consulta que deseja cancelar: ")

    if not id_busca.isdigit():
        print("\nID inválido! Digite apenas números.")
        return

    for consulta in consultas:

        if consulta["id"] == int(id_busca):

            print("\nConsulta encontrada!")
            print(f"Paciente: {consulta['paciente']}")
            print(f"Médico: {consulta['medico']}")
            print(f"Data: {consulta['data']}")
            print(f"Horário: {consulta['horario']}")
            print(f"Status atual: {consulta['status']}")

            if consulta["status"] == "Cancelada":
                print("\nEsta consulta já está cancelada!")
                return

            confirmacao = input(
                "\nTem certeza que deseja cancelar esta consulta? (s/n): "
            )

            if confirmacao.lower() == "s":
                consulta["status"] = "Cancelada"
                salvar_consultas()
                print("\nConsulta cancelada com sucesso!")

            else:
                print("\nCancelamento não realizado!")

            return

    print("\nConsulta não encontrada!")

# Menu principal
while True:
    print("\n===== AGENDA CLÍNICA =====")
    print("1 - Cadastrar consulta")
    print("2 - Listar consultas")
    print("3 - Buscar consulta")
    print("4 - Atualizar consulta")
    print("5 - Excluir consulta")
    print("6 - Cancelar consulta")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_consulta()

    elif opcao == "2":
        listar_consultas()

    elif opcao == "3":
        buscar_consulta()

    elif opcao == "4":
     atualizar_consulta()

    elif opcao == "5":
     excluir_consulta()

    elif opcao == "6":
     cancelar_consulta()

    elif opcao == "0":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida!")

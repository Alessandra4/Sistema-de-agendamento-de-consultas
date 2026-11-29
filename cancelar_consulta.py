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
                print("\nConsulta cancelada com sucesso!")

            else:
                print("\nCancelamento não realizado!")

            return

    print("\nConsulta não encontrada!")

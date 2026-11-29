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
                print("\nConsulta excluída com sucesso!")

            else:
                print("\nExclusão cancelada!")

            return

    print("\nConsulta não encontrada!")

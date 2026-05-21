# ==========================================================
# SISTEMA DE CONTROLE DE VEÍCULOS
# JR VEÍCULOS MULTIMARCAS LTDA
# ==========================================================

# Lista para armazenar os veículos
veiculos = []


# ==========================================================
# FUNÇÃO PARA CADASTRAR VEÍCULOS
# ==========================================================
def cadastrar_veiculo():

    try:
        print("\n========== CADASTRO DE VEÍCULO ==========")

        placa = input("Digite a placa do veículo: ").upper().strip()

        # Verifica se a placa já existe
        for veiculo in veiculos:
            if veiculo["placa"] == placa:
                print("ERRO: Veículo já cadastrado.")
                return

        modelo = input("Digite o modelo do veículo: ").strip()

        proprietario = input("Digite o nome do proprietário atual: ").strip()

        print("\nSituação do veículo:")
        print("1 - Estoque")
        print("2 - Vendido")

        opcao = input("Escolha a situação: ")

        if opcao == "1":
            situacao = "Estoque"
            comprador = "Não vendido"

        elif opcao == "2":
            situacao = "Vendido"
            comprador = input("Digite o nome do comprador: ").strip()

        else:
            print("Opção inválida.")
            return

        # Dicionário do veículo
        dados_veiculo = {
            "placa": placa,
            "modelo": modelo,
            "proprietario": proprietario,
            "situacao": situacao,
            "comprador": comprador
        }

        # Adiciona à lista
        veiculos.append(dados_veiculo)

        print("\nVeículo cadastrado com sucesso!")

    except Exception as erro:
        print(f"Erro ao cadastrar veículo: {erro}")


# ==========================================================
# FUNÇÃO PARA CONSULTAR VEÍCULO
# ==========================================================
def consultar_veiculo():

    try:
        print("\n========== CONSULTA DE VEÍCULO ==========")

        placa = input("Digite a placa para consulta: ").upper().strip()

        encontrado = False

        for veiculo in veiculos:

            if veiculo["placa"] == placa:

                print("\n===== DADOS DO VEÍCULO =====")
                print(f"Placa: {veiculo['placa']}")
                print(f"Modelo: {veiculo['modelo']}")
                print(f"Proprietário atual: {veiculo['proprietario']}")
                print(f"Situação: {veiculo['situacao']}")
                print(f"Comprador: {veiculo['comprador']}")

                encontrado = True
                break

        if not encontrado:
            print("Veículo não encontrado.")

    except Exception as erro:
        print(f"Erro durante a consulta: {erro}")


# ==========================================================
# FUNÇÃO PARA ALTERAR SITUAÇÃO
# ==========================================================
def alterar_situacao():

    try:
        print("\n========== ALTERAR SITUAÇÃO ==========")

        placa = input("Digite a placa do veículo: ").upper().strip()

        for veiculo in veiculos:

            if veiculo["placa"] == placa:

                print("\nSituação atual:", veiculo["situacao"])

                print("\n1 - Estoque")
                print("2 - Vendido")

                nova_opcao = input("Escolha a nova situação: ")

                if nova_opcao == "1":

                    veiculo["situacao"] = "Estoque"
                    veiculo["comprador"] = "Não vendido"

                elif nova_opcao == "2":

                    veiculo["situacao"] = "Vendido"

                    comprador = input(
                        "Digite o nome do comprador: "
                    ).strip()

                    veiculo["comprador"] = comprador

                else:
                    print("Opção inválida.")
                    return

                print("Situação alterada com sucesso!")
                return

        print("Veículo não encontrado.")

    except Exception as erro:
        print(f"Erro ao alterar situação: {erro}")


# ==========================================================
# FUNÇÃO PARA EXCLUIR VEÍCULO
# ==========================================================
def excluir_veiculo():

    try:
        print("\n========== EXCLUIR VEÍCULO ==========")

        placa = input("Digite a placa do veículo: ").upper().strip()

        for veiculo in veiculos:

            if veiculo["placa"] == placa:

                confirmacao = input(
                    f"Tem certeza que deseja excluir "
                    f"o veículo {placa}? (S/N): "
                ).upper()

                if confirmacao == "S":

                    veiculos.remove(veiculo)

                    print("Veículo removido com sucesso!")

                else:
                    print("Operação cancelada.")

                return

        print("Veículo não encontrado.")

    except Exception as erro:
        print(f"Erro ao excluir veículo: {erro}")


# ==========================================================
# FUNÇÃO PARA LISTAR VEÍCULOS
# ==========================================================
def listar_veiculos():

    try:
        print("\n========== LISTA DE VEÍCULOS ==========")

        if len(veiculos) == 0:
            print("Nenhum veículo cadastrado.")
            return

        for indice, veiculo in enumerate(veiculos, start=1):

            print(f"\nVeículo {indice}")
            print(f"Placa: {veiculo['placa']}")
            print(f"Modelo: {veiculo['modelo']}")
            print(f"Proprietário: {veiculo['proprietario']}")
            print(f"Situação: {veiculo['situacao']}")
            print(f"Comprador: {veiculo['comprador']}")

    except Exception as erro:
        print(f"Erro ao listar veículos: {erro}")


# ==========================================================
# MENU PRINCIPAL
# ==========================================================
def menu():

    while True:

        try:

            print("\n===================================")
            print(" SISTEMA DE CONTROLE DE VEÍCULOS ")
            print("===================================")

            print("1 - Cadastrar veículo")
            print("2 - Consultar veículo")
            print("3 - Alterar situação")
            print("4 - Excluir veículo")
            print("5 - Listar veículos")
            print("6 - Encerrar sistema")

            opcao = input("\nEscolha uma opção: ")

            if opcao == "1":
                cadastrar_veiculo()

            elif opcao == "2":
                consultar_veiculo()

            elif opcao == "3":
                alterar_situacao()

            elif opcao == "4":
                excluir_veiculo()

            elif opcao == "5":
                listar_veiculos()

            elif opcao == "6":
                print("\nSistema encerrado com sucesso.")
                break

            else:
                print("Opção inválida. Tente novamente.")

        except KeyboardInterrupt:
            print("\nOperação cancelada pelo usuário.")

        except Exception as erro:
            print(f"Erro no sistema: {erro}")


# ==========================================================
# INÍCIO DO SISTEMA
# ==========================================================
menu()
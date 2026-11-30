from services.default_useropts import (listar_minhaspassagens, deletar_minhaspassagens, listar_voos, comprar_passagens, listar_precos, listar_assentos_ocupados)
from regex.regex import (portao_parece_valido, assento_economica_parece_valido, assento_executiva_parece_valido)

from view.terminal import limpar_tela, aguardar_enter



def cancelar_minhapassagem(user_logged):
    limpar_tela()
    minhaspassagens = listar_minhaspassagens(user_logged[0])


    if not minhaspassagens:
        print("Nenhuma passagem encontrada.")
        return

    for opcao, minhapassagem in enumerate(minhaspassagens, start=1):
        (localizador, assento, classe, valor, data_compra, numero_voo, origem, destino, data_partida, hora_partida, portao) = minhapassagem
        print(
            f"{opcao} - {localizador} | Voo {numero_voo}: {origem} -> {destino} | "
            f"{data_partida:%d/%m/%Y} às {hora_partida} | Portão {portao}\n"
            f"Assento: {assento} | Classe: {classe} | "
            f"Valor pago: R$ {valor:.2f} | Compra: {data_compra:%d/%m/%Y}"
        )

    escolha = int(input("Escolha a passagem que você deseja cancelar: "))

    if escolha < 1 or escolha > len(minhaspassagens):
        print("Opção inválida.")
        return

    id_passagem_escolhida = minhaspassagens[escolha - 1][0]

    deletar_minhaspassagens(id_passagem_escolhida)

def ver_minhaspassagens(user_logged):
    limpar_tela()
    minhaspassagens = listar_minhaspassagens(user_logged[0])


    if not minhaspassagens:
        print("Nenhuma passagem encontrada.")
        return

    for opcao, minhapassagem in enumerate(minhaspassagens, start=1):
        (localizador, assento, classe, valor, data_compra, numero_voo, origem, destino, data_partida, hora_partida, portao) = minhapassagem
        print(
            f"{opcao} - {localizador} | Voo {numero_voo}: {origem} -> {destino} | "
            f"{data_partida:%d/%m/%Y} às {hora_partida} | Portão {portao}\n"
            f"Assento: {assento} | Classe: {classe} | "
            f"Valor pago: R$ {valor:.2f} | Compra: {data_compra:%d/%m/%Y}"
        )

def buy_passagem(user_logged):
    limpar_tela()
    voos = listar_voos()

    if not voos:
        print("Nenhum voos encontrado.")
        return

    for opcao, voo in enumerate(voos, start=1):
        id_voo, numero_voo, origem, destino, data, hora, portao, situacao, valor_economica, valor_executiva = voo
        print(
            f"{opcao} - Voo {numero_voo}: {origem} → {destino} | "
            f"{data:%d/%m/%Y} às {hora} | Portão {portao} | {situacao} "
            f"Valor economica: R$ {valor_economica} "
            f"Valor executiva: R$ {valor_executiva}"
        )
    escolha = int(input("Qual a opcao desejada? "))

    if escolha < 1 or escolha > len(voos):
        print("Opção inválida.")
        return


    id_voo_escolhido = voos[escolha - 1][0]

    listar_preco = listar_precos(id_voo_escolhido)

    if listar_preco is None:
        print("Não foi possível obter os preços do voo.")
        return

    valor_economica, valor_executiva = listar_preco

    print("Escolha sua Classe \n"
          f"1 - Economica {valor_economica}\n"
          f"2 - Executiva {valor_executiva}\n")

    optclasse = input("Digite a classe que você deseja: ").strip()

    if optclasse == "1":
        classe = "economica"
        valor = valor_economica
        assentos = [
            "A1", "A2", "A3", "B1", "B2", "B3",
            "C1", "C2", "C3", "D1", "D2", "D3",
        ]
    elif optclasse == "2":
        classe = "executiva"
        valor = valor_executiva
        assentos = ["E1", "E2", "E3", "F1", "F2", "F3"]

    else:
        print("Classe invalida")
        buy_passagem(user_logged)
        return


    assentos_ocupados = {
        linha[0]
        for linha in listar_assentos_ocupados(id_voo_escolhido)
    }

    print("Assentos ocupados em vermelho; disponíveis em verde:")

    for inicio in range(0, len(assentos), 6):
        grupo = assentos[inicio:inicio + 6]

        for posicao, assento in enumerate(grupo):
            if assento in assentos_ocupados:
                cor = "\033[91m"
            else:
                cor = "\033[92m"

            print(f"{cor}{assento}\033[0m", end="  ")

            if posicao == 2:
                print("   ", end="")

        print()

    while True:
        assento_escolhido = input("Escolha o assento desejado: ").strip().upper()

        if assento_escolhido not in assentos:
            print("Esse assento não existe nessa classe.")
        elif assento_escolhido in assentos_ocupados:
            print("Esse assento já está ocupado.")
        else:
            break

    comprar_passagens(
        user_logged[0], id_voo_escolhido, assento_escolhido, classe, valor,)


def panel(user_logged):
    while True:
        limpar_tela()
        print(f"\nBem-vindo(a), {user_logged[2]}")
        print("1 - Comprar passagem aérea")
        print("2 - Verificar minhas passagens")
        print("3 - Cancelar passagem")
        print("4 - Deslogar")

        opcao = input("Digite a opção: ")

        if opcao == "1":
            buy_passagem(user_logged)
            aguardar_enter()
        elif opcao == "2":
            ver_minhaspassagens(user_logged)
            aguardar_enter()
        elif opcao == "3":
            cancelar_minhapassagem(user_logged)
            aguardar_enter()
        elif opcao == "4":
            break
        else:
            print("Opção ainda não implementada ou inválida.")
            aguardar_enter()
from services.default_admopts import inserir_companhia_aerea, listar_companhias_aereas, inserir_aeronave, listar_aeronaves, inserir_voos, listar_voos, deletar_voos, deletar_aeronaves, deletar_companhia_aerea
from regex.regex import hora_parece_valida, cnpj_parece_valido, telefone_parece_valido, email_parece_valido, nome_parece_valido, senha_parece_valida, somente_numeros, portao_parece_valido, cidade_parece_valida
from datetime import datetime
from decimal import Decimal, InvalidOperation
from view.terminal import limpar_tela, aguardar_enter

def ler_tarifas_voo():
    valor_economica = ler_tarifa("econômica")
    valor_executiva = ler_tarifa("executiva")
    return valor_economica, valor_executiva

def list_companhiaaerea():
    limpar_tela()
    companhias = listar_companhias_aereas()
    if not companhias:
        print("Nenhuma companhia aérea encontrada.")
        return

    for opcao, companhia in enumerate(companhias, start=1):
        id_companhia, nome, cnpj = companhia
        print(f"{opcao} - {nome} (CNPJ: {cnpj})")

def adc_companhiaaerea():
    limpar_tela()
    while True:
        nome = input("Digite o nome da Companhia Aerea: ") #nome = Gol Linhas Aereas
        if nome_parece_valido(nome):
            break
        else:
            print("Nome de Companhia inválido.")
            continue
    while True:
        cnpj = input("Digite o CNPJ da companhia Aerea: ")
        if cnpj_parece_valido(cnpj):
            break
        else:
            print("CNPJ inválido. Use o formato 11.111.111/0001-11")
            continue
    while True:
        telefone = input("Digite o telefone da companhia Aerea: ")
        if telefone_parece_valido(telefone):
            break
        else:
            print("Telefone inválido. Use o formato 11 91234-5678")
            continue

    while True:
        email = input("Digite o email da companhia Aerea: ")
        if email_parece_valido(email):
            break
        else:
            print("E-mail inválido.")
            continue

    inserir_companhia_aerea(nome, cnpj, telefone, email)

def del_companhiaaerea():
    limpar_tela()
    companhias = listar_companhias_aereas()

    if not companhias:
        print("Nenhuma companhia aérea encontrada.")
        return

    for opcao, companhia in enumerate(companhias, start=1):
        id_companhia, nome, cnpj = companhia
        print(f"{opcao} - {nome} (CNPJ: {cnpj})")

    while True:
        texto = input("Escolha a Companhia Aerea: ").strip()

        if not texto.isdigit():
            print("Digite somente números.")
            continue

        escolha = int(texto)

        if 1 <= escolha <= len(companhias):
            break

        print(f"Escolha um número entre 1 e {len(companhias)}.")

    id_companhia_escolhida = companhias[escolha - 1][0]

    deletar_companhia_aerea(id_companhia_escolhida)


def ler_tarifa(nome_classe):
    while True:
        texto = input(f"Digite a tarifa da classe {nome_classe}: ").strip()

        try:
            valor = Decimal(texto.replace(",", "."))
        except InvalidOperation:
            print("Digite somente números como 100,50")
            continue

        if valor < 0:
            print("A tarifa não pode ser negativa.")
            continue

        return valor

def adc_aeronaves():
    limpar_tela()
    companhias = listar_companhias_aereas()

    if not companhias:
        print("Nenhuma companhia aérea encontrada.")
        return

    for opcao, companhia in enumerate(companhias, start=1):
        id_companhia, nome, cnpj = companhia
        print(f"{opcao} - {nome} (CNPJ: {cnpj})")

    while True:
        texto = input("Escolha a Companhia Aerea: ").strip()

        if not texto.isdigit():
            print("Digite o número da opção.")
            continue

        escolha = int(texto)

        if 1 <= escolha <= len(companhias):
            break

        print(f"Escolha um número entre 1 e {len(companhias)}.")

    id_companhia_escolhida = companhias[escolha - 1][0]

    while True:
        modelo = input("Digite o modelo da Aeronave: ")
        if senha_parece_valida(modelo):
            break
        else:
            print("O Nome do modelo da Aeronave não pode conter espaços")
            continue
    while True:
        fabricante = input("Digite o fabricante da Aeronave: ")
        if cidade_parece_valida(fabricante):
            break
        else:
            print("O Fabricante da Aeronave não pode conter números, ou espaços vazios")
            continue
    while True:
        ano_fabricacao = input("Digite o ano de fabricação: ")
        if somente_numeros(ano_fabricacao):
            break
        else:
            print("Digite somente o ano de fabricação somente números")
            continue
    while True:
        capacidade = input("Digite o capacidade da Aeronave: ")
        if somente_numeros(capacidade):
            break
        else:
            print("Digite somente números")

    inserir_aeronave(id_companhia_escolhida, modelo, fabricante, ano_fabricacao, capacidade)

def del_aeronaves():
    limpar_tela()
    aeronaves = listar_aeronaves()

    if not aeronaves:
        print("Nenhuma aeronaves encontrada.")
        return

    for opcao, aeronave in enumerate(aeronaves, start=1):
        id_aeronave, modelo, fabricante, nome = aeronave
        print(f"{opcao} - Modelo: {modelo} - Fabricante {fabricante} | Companhia {nome}")
    while True:
        texto = input("Escolha a aeronave: ").strip()

        if not texto.isdigit():
            print("Digite somente números.")
            continue

        escolha = int(texto)


        if 1 <= escolha <= len(aeronaves):
            break

        print(f"Escolha um número entre 1 e {len(aeronaves)}.")

    id_aeronave_escolhida = aeronaves[escolha - 1][0]

    deletar_aeronaves(id_aeronave_escolhida)

def list_aeronaves():
    limpar_tela()
    aeronaves = listar_aeronaves()

    if not aeronaves:
        print("Nenhuma aeronaves encontrada.")
        return

    for opcao, aeronave in enumerate(aeronaves, start=1):
        id_aeronave, modelo, fabricante, nome = aeronave
        print(f"{opcao} - Modelo: {modelo} - Fabricante {fabricante} | Companhia {nome}")


def adc_voos():
    limpar_tela()
    aeronaves = listar_aeronaves()

    if not aeronaves:
        print("Nenhuma aeronaves encontrada.")
        return

    for opcao, aeronave in enumerate(aeronaves, start=1):
        id_aeronave, modelo, fabricante, nome = aeronave
        print(f"{opcao} - Modelo: {modelo} - Fabricante {fabricante} | Companhia {nome}")
    while True:
        texto = input("Escolha a aeronave: ").strip()

        if not texto.isdigit():
            print("Digite somente números.")
            continue

        escolha = int(texto)

        if 1 <= escolha <= len(aeronaves):
            break

        print(f"Escolha um número entre 1 e {len(aeronaves)}.")

    id_aeronave_escolhida = aeronaves[escolha - 1][0]


    while True:
        cidade_origem = input("Digite o cidade origem: ")
        if cidade_parece_valida(cidade_origem):
            break
        else:
            print("Digite somente letras")
            continue
    while True:
        cidade_destino = input("Digite o cidade destino: ")
        if cidade_parece_valida(cidade_destino):
            break
        else:
            print("Digite somente letras")
            continue
    while True:
        data_partida_texto = input("Digite a data de partida do Voo (DD/MM/AAAA): ")
        try:
            data_partida = datetime.strptime(data_partida_texto, "%d/%m/%Y").date()
            break
        except ValueError:
            print("Data inválida.")
            continue
    while True:
        hora_partida = input("Digite a hora de partida (ex.: 9:30): ")

        if hora_parece_valida(hora_partida):
            break
        else:
            print("Digite uma hora entre 0:00 e 23:59.")
            continue

    while True:
        portao_embarque = input("Digite o portao embarque: ")
        if portao_parece_valido(portao_embarque):
            break
        else:
            print("Digite somente entre A-Z e 0-9 e as letras precisam ser maisculas")
            continue

    while True:
        limpar_tela()
        print("Escolha a situação do voo\n"
              "1 - programado\n"
              "2 - cancelado\n"
              "3 - concluido\n")
        opcao = input("Digite o situacao do Voo: ")
        if opcao == "1":
            situacao = "programado"
            break
        elif opcao == "2":
            situacao = "cancelado"
            break
        elif opcao == "3":
            situacao = "concluido"
            break
        else:
            print("Escolha uma opção válida")
            continue

    while True:
        tarifas = ler_tarifas_voo()
        if tarifas is None:
            return
        valor_economica, valor_executiva = tarifas

        inserir_voos(id_aeronave_escolhida, cidade_origem, cidade_destino, data_partida, hora_partida,
                               portao_embarque, situacao, valor_economica, valor_executiva, )


        break
def del_voos():
    limpar_tela()
    voos = listar_voos()

    if not voos:
        print("Nenhum voos encontrado.")
        return

    for opcao, voo in enumerate(voos, start=1):
        id_voo, numero_voo, origem, destino, data, hora, portao, situacao, nome = voo
        print(
            f"{opcao} - Voo {numero_voo}: {origem} → {destino} | "
            f"{data:%d/%m/%Y} às {hora} | Portão {portao} | {situacao} | Companhia {nome}"
        )

    while True:
        texto = input("Escolha o voo: ").strip()

        if not texto.isdigit():
            print("Digite somente números.")
            continue

        escolha = int(texto)

        if 1 <= escolha <= len(voos):
            break

        print(f"Escolha um número entre 1 e {len(voos)}.")

    id_voo_escolhido = voos[escolha - 1][0]

    deletar_voos(id_voo_escolhido)


def list_voos():
    limpar_tela()
    voos = listar_voos()

    if not voos:
        print("Nenhum voo encontrado.")
        return

    for opcao, voo in enumerate(voos, start=1):
        id_voo, numero_voo, origem, destino, data, hora, portao, situacao, nome_companhia = voo

        print(
            f"{opcao} - Voo {numero_voo}: {origem} → {destino} | "
            f"{data:%d/%m/%Y} às {hora} | Portão {portao} | "
            f"{situacao} | Companhia: {nome_companhia}"
        )

def adm_panel(user_logged):
    while True:
        limpar_tela()

        print(f"Bem vindo: {user_logged[1]}\n"
              "1 - Configurações de Voos\n"
              "2 - Configurações de Aeronaves\n"
              "3 - Configurações de Companhia Aérea\n"
              "4 - Deslogar\n")

        opcao = int(input("Digite a Opção: "))

        if opcao == 1:
            limpar_tela()
            print("Escolha a opção para a Voo\n"
                "1 - Adicionar Voo\n"
                "2 - Remover Voo\n"
                "3 - Listar Voos\n"
                "4 - Voltar")
            opcao = int(input("Digite a Opção: "))
            if opcao == 1:
                adc_voos()
                aguardar_enter()
            elif opcao == 2:
                del_voos()
                aguardar_enter()
            elif opcao == 3:
                list_voos()
                aguardar_enter()
            elif opcao == 4:
                    continue
        elif opcao == 2:
            limpar_tela()
            print("PARA DELETAR AERONAVES CERTIFIQUE-SE DE QUE NÃO EXISTE NENHUM VOO CADASTRADO NESSA AERONAVE!!!")

            print("Escolha a opção para a Aeronave\n"
                "1 - Adicionar Aeronave\n"
                "2 - Remover Aeronave\n"
                "3 - Listar Aeronaves\n"
                "4 - Voltar")
            opcao = int(input("Digite a Opção: "))
            if opcao == 1:
                adc_aeronaves()
                aguardar_enter()
            elif opcao == 2:
                del_aeronaves()
                aguardar_enter()
            elif opcao == 3:
                list_aeronaves()
                aguardar_enter()
            elif opcao == 4:
                    continue
        elif opcao == 3:
            limpar_tela()
            print("PARA DELETAR COMPANHIA AÉREAS CERTIFIQUE-SE DE QUE NÃO EXISTE NENHUMA AÉRONAVE CADASTRADA NESSA COMPANHIA AÉREA!!!")

            print("Escolha a opção para a Companhia Aérea\n"
                "1 - Adicionar Companhia Aérea\n"
                "2 - Remover Companhia Aérea\n"
                "3 - Listar Companhias Aéreas\n"
                "4 - Voltar")
            opcao = int(input("Digite a Opção: "))
            if opcao == 1:
                adc_companhiaaerea()
                aguardar_enter()
            elif opcao == 2:
                del_companhiaaerea()
                aguardar_enter()
            elif opcao == 3:
                list_companhiaaerea()
                aguardar_enter()
            elif opcao == 4:
                    continue
        elif opcao == 4:
            return
        else:
            print("Digite uma opção válida!")
            aguardar_enter()

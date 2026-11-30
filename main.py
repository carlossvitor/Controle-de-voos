from services.user_services import inserir_usuarioadm, login_adm, inserir_passageiros, login
from view.user_view import panel
from regex.regex import cpf_parece_valido, cnpj_parece_valido, telefone_parece_valido, email_parece_valido, \
    nome_parece_valido, senha_parece_valida, somente_letras
from view.admin_view import adm_panel
from view.terminal import limpar_tela, aguardar_enter
from datetime import datetime
import pwinput


while True:
    limpar_tela()
    print("1 - Criar novo usuário como Administrador\n"
          "2 - Login como Administrador\n"
          "3 - Criar novo usuário\n"
          "4 - Login como usuário\n"
          "5 - Sair do programa\n")
    opcao = input("Digite a opção: ")

    if opcao == "1":
        limpar_tela()
        while True:
            adm_username = input("Digite seu Nome de Administrador: ")
            if somente_letras(adm_username):
                break
            else:
                print("Digite somente letras no nome")
                continue


        while True:
            adm_email = input("Digite seu e-mail: ")
            if email_parece_valido(adm_email):
                break
            else:
                print("E-mail inválido. Use o formato exemplo@exemplo.com")


        while True:
            adm_senha = pwinput.pwinput("Digite sua senha: ", mask="*")
            if senha_parece_valida(adm_senha):
                break
            else:
                print("Senha inválida, não coloque espaços ou senha vazia")
                continue

        inserir_usuarioadm(adm_username, adm_email, adm_senha)
        aguardar_enter()

    elif opcao == "2":
        limpar_tela()
        adm_email = input("Digite seu e-mail: ")
        adm_senha = pwinput.pwinput("Digite sua senha: ", mask="*") #
        adm_logged = login_adm(adm_email, adm_senha)

        if adm_logged:
            adm_panel(adm_logged)
        else:
            print("Usuário ou senha incorreto.")
        aguardar_enter()

    elif opcao == "3":
        limpar_tela()
        while True:
            cpf = input("Digite seu CPF: ")
            if cpf_parece_valido(cpf):
                break
            else:
                print("Cpf inválido. Use o formato 00011122234")
                continue
        while True:
            nome = input("Digite seu nome: ")
            if nome_parece_valido(nome):
                break
            else:
                print("Nome inválido. Use o formato 'Nome Sobrenome'")
                continue

        while True:
            data_nascimento_texto = input("Digite sua data de nascimento (DD/MM/AAAA): ")
            try:
                data_nascimento = datetime.strptime(data_nascimento_texto, "%d/%m/%Y").date()
                break
            except ValueError:
                print("Data inválida. Use o formato 30/12/2026.")
                continue

        while True:
            telefone = input("Digite seu telefone: ")

            if telefone_parece_valido(telefone):
                break
            else:
                print("Telefone inválido. Use o formato 11 91234-5678")
                continue


        while True:
            email = input("Digite seu e-mail: ")

            if email_parece_valido(email):
                break
            else:
                print("E-mail inválido. Use o formato exemplo@exemplo.com")
                continue
        while True:
            senha = pwinput.pwinput("Digite sua senha: ", mask="*")
            if senha_parece_valida(senha):
                break
            else:
                print("Senha inválida, não coloque espaços ou senha vazia")
                continue

        inserir_passageiros(cpf, nome, data_nascimento, telefone, email, senha)
        aguardar_enter()

    elif opcao == "4":
        limpar_tela()
        email = input("Digite seu e-mail: ")
        senha = pwinput.pwinput("Digite sua senha: ", mask="*")
        user_logged = login(email, senha)

        if user_logged:
            panel(user_logged)
        else:
            print("Usuário ou senha incorreto.")
        aguardar_enter()

    elif opcao == "5":
        break

    else:
        print("Digite uma opção válida.")
        aguardar_enter()

from config.db import criar_conexao
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError

ph = PasswordHasher()



def inserir_usuarioadm(adm_username: str, adm_email: str, adm_senha: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()
        sql = "INSERT INTO controle_voos.usuarios_adm (adm_username, adm_email, adm_senha) VALUES (%s, %s, %s)"
        adm_senha_hash = ph.hash(adm_senha)
        cursor.execute(sql, (adm_username, adm_email, adm_senha_hash))
        con.commit()
        print("Usuário criado com sucesso!")
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def login_adm (adm_email: str, adm_senha: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()
        sql = "SELECT id_usuario, adm_username, adm_email, adm_senha FROM controle_voos.usuarios_adm WHERE adm_email = %s"
        cursor.execute(sql, (adm_email,))
        user = cursor.fetchone()
        if user is None:
            return None

        try:
            ph.verify(user[3], adm_senha)
        except (VerifyMismatchError, InvalidHashError):
            return None

        return user[:3]
    except Exception as e:
        print(e)
        return None
    finally:
        cursor.close()
        con.close()



def inserir_passageiros(cpf: str, nome: str, data_nascimento: str, telefone: str, email: str, senha: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()
        sql = "INSERT INTO controle_voos.passageiros (cpf, nome, data_nascimento, telefone, email, senha) VALUES (%s, %s, %s, %s, %s, %s)"
        senha_hash = ph.hash(senha)
        cursor.execute(sql, (cpf, nome, data_nascimento, telefone, email, senha_hash))
        con.commit()
        print("Usuário criado com sucesso!")
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def login (email: str, senha: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()
        sql = "SELECT * FROM controle_voos.passageiros WHERE email = %s"
        cursor.execute(sql, (email,))
        user = cursor.fetchone()

        if user is None:
            return None

        try:
            ph.verify(user[6], senha)
        except (VerifyMismatchError, InvalidHashError):
            return None

        return user[:6]
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

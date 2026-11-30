from config.db import criar_conexao

def listar_minhaspassagens(id_passageiro: int):
    try:
        con = criar_conexao()
        cursor = con.cursor()
        sql = ("SELECT p.codigo_localizador, p.assento, p.classe, p.valor, p.data_compra, "
               "v.numero_voo, v.cidade_origem, v.cidade_destino, v.data_partida, v.hora_partida, v.portao_embarque "
               "FROM controle_voos.passagens AS p JOIN controle_voos.voos AS v ON v.id_voo = p.id_voo WHERE p.id_passageiro = %s ORDER BY p.data_compra DESC")
        cursor.execute(sql, (id_passageiro,))
        return cursor.fetchall()
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def deletar_minhaspassagens(codigo_localizador: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "DELETE FROM controle_voos.passagens WHERE codigo_localizador=%s"
        cursor.execute(sql, (codigo_localizador,))
        con.commit()
        print("Aeronave deletada com sucesso!")
        # return cursor.fetchall()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def listar_voos():
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT id_voo, numero_voo, cidade_origem, cidade_destino, data_partida, hora_partida, portao_embarque, situacao, valor_economica, valor_executiva FROM controle_voos.voos ORDER BY data_partida, hora_partida"
        cursor.execute(sql)
        return cursor.fetchall()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def comprar_passagens(id_passageiro: str, id_voo: str, assento: str, classe: str, valor: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "INSERT INTO controle_voos.passagens (id_passageiro, id_voo, assento, classe, valor) VALUES (%s, %s, %s, %s, %s)"

        cursor.execute(sql, (id_passageiro, id_voo, assento, classe, valor))
        con.commit()
        print("Passagem comprada com sucesso!")
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def listar_precos(id_voo):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT valor_economica, valor_executiva FROM controle_voos.voos WHERE id_voo=%s"
        cursor.execute(sql, (id_voo,))
        return cursor.fetchone()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def listar_assentos_ocupados(id_voo):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT assento FROM controle_voos.passagens WHERE id_voo = %s"

        cursor.execute(sql, (id_voo,))
        return cursor.fetchall()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

from config.db import criar_conexao

def inserir_voos(id_aeronave: int, cidade_origem: str, cidade_destino: str, data_partida, hora_partida, portao_embarque: str, situacao: str, valor_economica, valor_executiva):
    try:
        con = criar_conexao()
        cursor = con.cursor()
        sql = "INSERT INTO controle_voos.voos (id_aeronave, cidade_origem, cidade_destino, data_partida, hora_partida, portao_embarque, situacao, valor_economica, valor_executiva) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
        cursor.execute(sql, (id_aeronave, cidade_origem, cidade_destino, data_partida, hora_partida, portao_embarque, situacao, valor_economica, valor_executiva))
        con.commit()
        print("Voo adicionado com sucesso!")
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def inserir_companhia_aerea(nome: str, cnpj: str, telefone: str, email: str):
    try:
        con = criar_conexao()
        cursor = con.cursor() #Interagir com o banco de dados
        sql = "INSERT INTO controle_voos.companhias_aereas (nome, cnpj, telefone_contato, email) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nome, cnpj, telefone, email))
        con.commit()
        print("Companhia Aerea adicionada com sucesso!")
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def inserir_aeronave(id_companhia_aerea: str, modelo: str, fabricante: str, ano_fabricacao: str, capacidade: str):
    try:
        con = criar_conexao()
        cursor = con.cursor() #Interagir com o banco de dados
        sql = "INSERT INTO controle_voos.aeronaves (id_companhia_aerea, modelo, fabricante, ano_fabricacao, capacidade) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(sql, (id_companhia_aerea, modelo, fabricante, ano_fabricacao, capacidade))
        con.commit()
        print("Aeronave adicionada com sucesso!")
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def listar_companhias_aereas():
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT id_companhia_aerea, nome, cnpj FROM controle_voos.companhias_aereas ORDER BY nome"
        cursor.execute(sql)
        return cursor.fetchall()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def listar_aeronaves():
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT a.id_aeronave, a.modelo, a.fabricante, c.nome FROM controle_voos.aeronaves AS a JOIN controle_voos.companhias_aereas AS c ON a.id_companhia_aerea = c.id_companhia_aerea ORDER BY fabricante"
        cursor.execute(sql)
        return cursor.fetchall()

    except Exception as e:
        print(e)

    finally:
        cursor.close()
        con.close()

def listar_voos():
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT v.id_voo, v.numero_voo, v.cidade_origem, v.cidade_destino, v.data_partida, v.hora_partida, v.portao_embarque, v.situacao, c.nome FROM controle_voos.voos AS v JOIN controle_voos.aeronaves AS a ON v.id_aeronave = a.id_aeronave JOIN controle_voos.companhias_aereas AS c ON a.id_companhia_aerea = c.id_companhia_aerea ORDER BY v.data_partida, v.hora_partida;"
        cursor.execute(sql)
        return cursor.fetchall()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def deletar_voos(id_voo):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "DELETE FROM controle_voos.voos WHERE id_voo=%s"
        cursor.execute(sql, (id_voo,))
        con.commit()
        print("Voo deletado com sucesso!")
        return cursor.fetchall()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def deletar_aeronaves(id_aeronave):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "DELETE FROM controle_voos.aeronaves WHERE id_aeronave=%s"
        cursor.execute(sql, (id_aeronave,))
        con.commit()
        print("Aeronave deletada com sucesso!")
        return cursor.fetchall()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()

def deletar_companhia_aerea(id_companhia_aerea):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "DELETE FROM controle_voos.companhias_aereas WHERE id_companhia_aerea=%s"
        cursor.execute(sql, (id_companhia_aerea,))
        con.commit()
        print("Companhia Aerea deletada com sucesso!")
        # return cursor.fetchall()

    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()


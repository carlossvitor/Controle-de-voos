import psycopg2

def criar_conexao():
    try:
        conn = psycopg2.connect(
            dbname='controle_voos',
            user='admin',
            password='admin',
            host='localhost',
            port='5432'
        )
        return conn
    except Exception as e:
        print(f"Erro na conexão: {e}")
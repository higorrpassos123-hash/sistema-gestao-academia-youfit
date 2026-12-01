import mysql.connector

def criar_conexao():
    try:
        conn = mysql.connector.connect(
            database='academia',
            user='root',
            password='sua_senha_aqui',
            host='localhost',
            port='3306'
        )
        return conn
    except Exception as e:
        print(f"Erro de conexão: {e}")
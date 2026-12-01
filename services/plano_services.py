from config.db import criar_conexao

def listar_planos():
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT id_plano, nome, preco, duracao, exclusividade FROM PLANO"
        cursor.execute(sql)
        planos = cursor.fetchall()
        return planos

    except Exception as e:
        print(f"Erro ao buscar planos: {e}")
        return []
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()
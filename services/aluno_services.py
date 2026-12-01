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

def cadastrar_aluno(id_plano: int, nome: str, email: str, endereco: str, idade: int, cpf: str, telefone: str):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql_aluno = "INSERT INTO ALUNO (id_plano, nome, email, endereco, idade, cpf, telefone) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        cursor.execute(sql_aluno, (id_plano, nome, email, endereco, idade, cpf, telefone))
        id_aluno_criado = cursor.lastrowid

        cursor.execute("SELECT preco FROM PLANO WHERE id_plano = %s", (id_plano,))
        preco_plano = cursor.fetchone()[0]

        sql_mensalidade = "INSERT INTO MENSALIDADES (id_aluno, valor, data, status) VALUES (%s, %s, CURDATE(),'Pendente')"

        cursor.execute(sql_mensalidade, (id_aluno_criado, preco_plano))
        con.commit()

        return login_aluno(email, cpf)

    except Exception as e:
        print(f"Erro ao cadastrar aluno {e}")
        return None
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

def login_aluno(email: str, cpf: str):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """
            SELECT a.id_aluno, a.nome, a.email, a.cpf, p.nome 
            FROM ALUNO a 
            INNER JOIN PLANO p ON a.id_plano = p.id_plano
            WHERE a.email = %s AND a.cpf = %s
        """
        cursor.execute(sql, (email, cpf))
        return cursor.fetchone()

    except Exception as e:
        print(f"Erro ao fazer login {e}")
        return None
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

def alterar_plano_aluno(id_aluno: int, novo_id_plano: int):
    con = None
    cursor = None

    try:
        con = criar_conexao()
        cursor = con.cursor()

        cursor.execute("UPDATE ALUNO SET id_plano = %s WHERE id_aluno = %s", (novo_id_plano, id_aluno))

        cursor.execute("SELECT preco FROM PLANO WHERE id_plano = %s", (novo_id_plano,))
        novo_preco = cursor.fetchone()[0]

        cursor.execute("UPDATE MENSALIDADES SET valor = %s WHERE id_aluno=%s AND status = 'Pendente'",
        (novo_preco, id_aluno)
    )
        con.commit()
        return True
    except Exception as e:
        print(f"Erro ao alterar plano {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if con: 
            con.close()

def ver_mensalidade_aluno(id_aluno):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """ 
        SELECT m.id_pagamento, p.nome, m.valor, m.data, m.status
        FROM MENSALIDADES m
        INNER JOIN ALUNO a ON m.id_aluno = a.id_aluno
        INNER JOIN PLANO p ON a.id_plano = p.id_plano
        WHERE m.id_aluno = %s
        ORDER BY m.data DESC
    """
        cursor.execute(sql, (id_aluno,))
        return cursor.fetchall()

    except Exception as e:
        print(f"Erro ao buscar mensaliade: {e}")
        return[]
    finally:
        if cursor:
            cursor.close()
        if con: 
            con.close()

def listar_professores(filtro_nome: str = ""):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """
            SELECT id_professor, nome, especialidade , email
            FROM PROFESSORES
            WHERE nome LIKE %s
            ORDER BY nome ASC
        """
        cursor.execute(sql, (f"%{filtro_nome}%",))
        return cursor.fetchall()
    except Exception as e:
        print(f"Erro ao listar os professores: {e}")
        return []
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

def escolher_professor(id_aluno: int, id_professor: int):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        cursor.execute("SELECT id_orientacao FROM ORIENTACAO WHERE id_aluno = %s", (id_aluno,))
        ja_tem = cursor.fetchone()
        if ja_tem:
            cursor.execute("UPDATE ORIENTACAO SET id_professor = %s WHERE id_aluno = %s", (id_professor, id_aluno))
        else:
            cursor.execute("INSERT INTO ORIENTACAO(id_aluno, id_professor) VALUES (%s, %s)", (id_aluno, id_professor))

        con.commit()
        return True
    except Exception as e: 
        print(f"Erro ao vincular professor: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

def ver_treinos_aluno(id_aluno: int):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """
            SELECT t.nome, t.objetivo, e.nome, e.agrupamento_muscular
            FROM PRESCRICAO pr
            INNER JOIN TREINOS t ON pr.id_treinos = t.id_treinos
            INNER JOIN ITEM_TREINO it ON t.id_treinos = it.id_treinos
            INNER JOIN EXERCICIOS e ON it.id_exercicios = e.id_exercicios
            WHERE pr.id_alunos = %s
            ORDER BY t.nome ASC
        """
        cursor.execute(sql,(id_aluno,))
        return cursor.fetchall()

    except Exception as e:
        print(f"Erro ao buscar treinos: {e}")
        return[]
    finally:
        if cursor: 
            cursor.close()
        if con:
            con.close()

def deletar_aluno(id_aluno: int):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        cursor.execute("DELETE FROM MENSALIDADES WHERE id_aluno = %s", (id_aluno,))
        cursor.execute("DELETE FROM ORIENTACAO WHERE id_aluno = %s", (id_aluno,))
        cursor.execute("DELETE FROM PRESCRICAO WHERE id_alunos = %s", (id_aluno,))
        cursor.execute("DELETE FROM ALUNO WHERE id_aluno = %s", (id_aluno,))

        con.commit()
        return True

    except Exception as e:
        print(f"Erro ao deletar aluno: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

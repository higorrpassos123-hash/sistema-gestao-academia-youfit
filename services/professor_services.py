import bcrypt
from config.db import criar_conexao

SENHA_MESTRA_HASH = bcrypt.hashpw("prof123".encode("utf-8"), bcrypt.gensalt())

def verificar_senha_mestra(senha_digitada: str) -> bool:
    return bcrypt.checkpw(senha_digitada.encode("utf-8"), SENHA_MESTRA_HASH)

def cadastrar_professor(nome: str, telefone: str, especialidade: str, cpf: str, email: str, endereco: str, salario: float):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()
        sql = """
        INSERT INTO PROFESSORES(nome, telefone, especialidade, cpf, email, endereco, salario)
        VALUES (%s, %s, %s, %s, %s, %s, %s )
    """
        cursor.execute(sql, (nome, telefone, especialidade, cpf, email, endereco, salario))
        con.commit()
        return login_professor(email, cpf)

    except Exception as e:
        print(f"Erro ao cadastrar professor: {e}")
        return None
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

def login_professor(email: str, cpf: str):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """
            SELECT id_professor, nome, especialidade, email, cpf
            FROM PROFESSORES 
            WHERE email = %s AND cpf = %s
        """
        cursor.execute(sql, (email, cpf))
        return cursor.fetchone()
    except Exception as e:
        print(f"Erro ao fazer login do professor: {e}")
        return None
    finally:
        if cursor:
            cursor.close()
        if con: 
            con.close()

def listar_meus_alunos(id_professor: int):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """
            SELECT a.id_aluno, a.nome, a.idade, p.nome
            FROM ORIENTACAO o
            INNER JOIN ALUNO a ON o.id_aluno = a.id_aluno
            INNER JOIN PLANO p ON a.id_plano = p.id_plano
            WHERE o.id_professor = %s
            ORDER BY a.nome ASC
        """
        cursor.execute(sql, (id_professor,))
        return cursor.fetchall()

    except Exception as e: 
        print(f"Erro ao listar alunos do professor: {e}")
        return[]
    finally:
        if cursor:
            cursor.close()
        if con:
           con.close()

def criar_treino_para_aluno(id_professor: int, id_aluno: int, nome_treino: str, objetivo: str, tipo: str):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """
            INSERT INTO TREINOS (id_professor, nome, objetivo, data_de_criacao, tipo)
            VALUES(%s, %s, %s, CURDATE(), %s)
        """
        cursor.execute(sql, (id_professor, nome_treino, objetivo, tipo))
        id_treino_criado = cursor.lastrowid

        sql_prescricao = "INSERT INTO PRESCRICAO (id_alunos, id_treinos) VALUES (%s, %s)"
        cursor.execute(sql_prescricao, (id_aluno, id_treino_criado))

        con.commit()
        return id_treino_criado
    except Exception as e:
        print(f"Erro ao criar treino: {e}")
        return None
    finally:
        if cursor:
            cursor.close()
        if con: 
            con.close()


def adicionar_exercicio_treino(id_treino: int, nome_exercicio: str, agrupamento_muscular: str):
    con = None
    cursor = None

    try:
        con = criar_conexao()
        cursor = con.cursor()
        
        cursor.execute("SELECT id_exercicios FROM EXERCICIOS WHERE nome = %s", (nome_exercicio,))
        existente = cursor.fetchone()

        if existente:
            id_exercicio = existente[0]
        else: 
            cursor.execute("INSERT INTO EXERCICIOS (nome, agrupamento_muscular) VALUES (%s, %s)", (nome_exercicio, agrupamento_muscular))
            id_exercicio = cursor.lastrowid

        cursor.execute("INSERT INTO ITEM_TREINO (id_treinos, id_exercicios) VALUES (%s, %s)", (id_treino, id_exercicio))

        con.commit()
        return True

    except Exception as e:
        print(f"Erro ao adicionar exercicio: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

def listar_treinos_professores(id_professor: int):
    con = None
    cursor = None

    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """
            SELECT t.id_treinos, t.nome, t.objetivo, a.nome
            FROM TREINOS t
            INNER JOIN PRESCRICAO pr ON t.id_treinos = pr.id_treinos
            INNER JOIN ALUNO a ON pr.id_alunos = a.id_aluno
            WHERE t.id_professor = %s
            ORDER BY t.nome ASC
        """
        cursor.execute(sql, (id_professor,))
        return cursor.fetchall()

    except Exception as e:
        print(f"Erro ao listar treinos: {e}")
        return []
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

def deletar_treino(id_treino: int, id_professor: int):
    con = None
    cursor = None

    try:
        con = criar_conexao()
        cursor = con.cursor()

        cursor.execute("SELECT id_treinos FROM TREINOS WHERE id_treinos = %s AND id_professor = %s", (id_treino, id_professor))
        if not cursor.fetchall():
            return False

        cursor.execute("DELETE FROM ITEM_TREINO WHERE id_treinos = %s", (id_treino,))
        cursor.execute("DELETE FROM PRESCRICAO WHERE id_treinos = %s", (id_treino,))
        cursor.execute("DELETE FROM TREINOS WHERE id_treinos = %s AND id_professor = %s", (id_treino, id_professor))

        con.commit()
        return True
    
    except Exception as e:
        print(f"Erro ao deletar treino: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


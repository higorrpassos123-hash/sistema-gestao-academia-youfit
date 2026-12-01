import os
import sys

from services.aluno_services import (
    listar_planos,
    cadastrar_aluno,
    login_aluno,
    alterar_plano_aluno,
    ver_mensalidade_aluno,
    listar_professores,
    escolher_professor,
    ver_treinos_aluno,
    deletar_aluno,
)

from services.professor_services import (
    verificar_senha_mestra,
    cadastrar_professor,
    login_professor,
    listar_meus_alunos,
    criar_treino_para_aluno,
    adicionar_exercicio_treino,
    listar_treinos_professores,
    deletar_treino,
)


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def pausar():
    input("\nPressione ENTER para continuar...")


def sair_sistema():
    limpar_tela()
    print("Encerrando o sistema da academia. Até logo!")
    sys.exit()


# ==========================================
# ÁREA DO ALUNO
# ==========================================
def menu_aluno_logado(aluno):
    while True:
        id_aluno, nome, email, cpf, nome_plano = aluno
        limpar_tela()
        print("=========================================")
        print(f" ÁREA DO ALUNO | {nome}")
        print(f" Plano atual: {nome_plano}")
        print("=========================================")
        print("[1] Mudar de plano")
        print("[2] Ver minha mensalidade")
        print("[3] Escolher professor")
        print("[4] Ver meus treinos e exercícios")
        print("[5] Excluir meu cadastro")
        print("[9] Voltar (Sair da conta)")
        print("[0] Sair do sistema")
        print("=========================================")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            sair_sistema()
        elif opcao == "9":
            return
        elif opcao == "1":
            limpar_tela()
            print("=== MUDAR DE PLANO ===")
            planos = listar_planos()
            ids_validos = [p[0] for p in planos]
            for p in planos:
                print(f"[{p[0]}] {p[1]} - R$ {p[2]} ({p[3]} dias) | {p[4]}")
            print("\n[9] Voltar | [0] Sair do sistema")

            escolha = input("\nDigite o ID do novo plano: ").strip()
            if escolha == "0":
                sair_sistema()
            elif escolha == "9":
                continue

            if escolha.isdigit() and int(escolha) in ids_validos:
                if alterar_plano_aluno(id_aluno, int(escolha)):
                    print("\nPlano atualizado com sucesso!")
                    aluno = login_aluno(email, cpf)
            else:
                print("\nPlano inválido.")
            pausar()

        elif opcao == "2":
            limpar_tela()
            print("=== MINHAS MENSALIDADES ===")
            mensalidades = ver_mensalidade_aluno(id_aluno)
            if not mensalidades:
                print("Nenhuma mensalidade encontrada.")
            else:
                for m in mensalidades:
                    print(f"Pagamento #{m[0]} | Plano: {m[1]} | Valor: R$ {m[2]} | Data: {m[3]} | Status: {m[4]}")
            pausar()

        elif opcao == "3":
            limpar_tela()
            print("=== ESCOLHER PROFESSOR ===")
            filtro = input("Buscar professor por nome (ou pressione ENTER para ver todos): ").strip()
            professores = listar_professores(filtro)

            if not professores:
                print("\nNão há professores disponíveis no momento.")
                pausar()
                continue

            ids_prof = [prof[0] for prof in professores]
            print("\nProfessores encontrados:")
            for prof in professores:
                print(f"[{prof[0]}] {prof[1]} | Especialidade: {prof[2]} | E-mail: {prof[3]}")
            print("\n[9] Voltar | [0] Sair do sistema")

            escolha = input("\nDigite o ID do professor desejado: ").strip()
            if escolha == "0":
                sair_sistema()
            elif escolha == "9":
                continue

            if escolha.isdigit() and int(escolha) in ids_prof:
                if escolher_professor(id_aluno, int(escolha)):
                    print("\nProfessor vinculado com sucesso!")
            else:
                print("\nID de professor inválido.")
            pausar()

        elif opcao == "4":
            limpar_tela()
            print("=== MEUS TREINOS E EXERCÍCIOS ===")
            treinos = ver_treinos_aluno(id_aluno)
            if not treinos:
                print("Não há exercícios para fazer ainda.")
            else:
                for t in treinos:
                    print(f"Treino: {t[0]} ({t[1]}) -> Exercício: {t[2]} | Grupo: {t[3]}")
            pausar()

        elif opcao == "5":
            limpar_tela()
            print("=== EXCLUIR CADASTRO ===")
            confirmar = input("Tem certeza que deseja apagar sua conta? (S/N): ").strip().upper()
            if confirmar == "S":
                if deletar_aluno(id_aluno):
                    print("\nCadastro excluído com sucesso.")
                    pausar()
                    return
            else:
                print("\nOperação cancelada.")
                pausar()

        else:
            print("\nOpção inválida.")
            pausar()


def fluxo_aluno():
    while True:
        limpar_tela()
        print("=========================================")
        print(" MENU DO ALUNO")
        print("=========================================")
        print("[1] Já possuo cadastro (Entrar)")
        print("[2] Criar novo cadastro")
        print("[9] Voltar")
        print("[0] Sair do sistema")
        print("=========================================")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            sair_sistema()
        elif opcao == "9":
            return
        elif opcao == "1":
            limpar_tela()
            print("=== LOGIN DO ALUNO ===")
            print("(Digite 9 no e-mail para voltar ou 0 para sair)\n")
            email = input("E-mail: ").strip()
            if email == "0":
                sair_sistema()
            elif email == "9":
                continue

            cpf = input("CPF: ").strip()
            aluno = login_aluno(email, cpf)
            if aluno:
                menu_aluno_logado(aluno)
            else:
                print("\nE-mail ou CPF não encontrados.")
                pausar()

        elif opcao == "2":
            limpar_tela()
            print("=== CADASTRO DE ALUNO ===")
            planos = listar_planos()
            ids_validos = [p[0] for p in planos]

            print("\nPlanos disponíveis:")
            for p in planos:
                print(f"[{p[0]}] {p[1]} - R$ {p[2]} ({p[3]} dias) | {p[4]}")
            print("\n[9] Voltar | [0] Sair do sistema")

            escolha_plano = input("\nEscolha o ID do plano: ").strip()
            if escolha_plano == "0":
                sair_sistema()
            elif escolha_plano == "9":
                continue

            if not (escolha_plano.isdigit() and int(escolha_plano) in ids_validos):
                print("\nPlano inválido.")
                pausar()
                continue

            nome = input("Nome completo: ").strip()
            email = input("E-mail: ").strip()
            endereco = input("Endereço: ").strip()
            try:
                idade = int(input("Idade: ").strip())
            except ValueError:
                print("\nIdade inválida. Digite apenas números.")
                pausar()
                continue
            cpf = input("CPF: ").strip()
            telefone = input("Telefone: ").strip()

            aluno = cadastrar_aluno(int(escolha_plano), nome, email, endereco, idade, cpf, telefone)
            if aluno:
                print("\nCadastro realizado com sucesso!")
                pausar()
                menu_aluno_logado(aluno)
            else:
                pausar()
        else:
            print("\nOpção inválida.")
            pausar()


# ==========================================
# ÁREA DO PROFESSOR
# ==========================================
def menu_professor_logado(professor):
    id_professor, nome, especialidade, email, cpf = professor

    while True:
        limpar_tela()
        print("=========================================")
        print(f" ÁREA DO PROFESSOR | {nome}")
        print(f" Especialidade: {especialidade}")
        print("=========================================")
        print("[1] Ver meus alunos")
        print("[2] Passar treino e exercícios para um aluno")
        print("[3] Ver treinos criados por mim")
        print("[4] Excluir um treino")
        print("[9] Voltar (Sair da conta)")
        print("[0] Sair do sistema")
        print("=========================================")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            sair_sistema()
        elif opcao == "9":
            return
        elif opcao == "1":
            limpar_tela()
            print("=== MEUS ALUNOS ===")
            alunos = listar_meus_alunos(id_professor)
            if not alunos:
                print("Nenhum aluno escolheu você como professor ainda.")
            else:
                for a in alunos:
                    print(f"ID: {a[0]} | Nome: {a[1]} | Idade: {a[2]} anos | Plano: {a[3]}")
            pausar()

        elif opcao == "2":
            limpar_tela()
            print("=== PASSAR TREINO PARA ALUNO ===")
            alunos = listar_meus_alunos(id_professor)
            if not alunos:
                print("Você ainda não possui alunos vinculados para passar treino.")
                pausar()
                continue

            ids_alunos = [a[0] for a in alunos]
            for a in alunos:
                print(f"[{a[0]}] {a[1]} (Plano: {a[3]})")
            print("\n[9] Voltar | [0] Sair do sistema")

            escolha_aluno = input("\nDigite o ID do aluno: ").strip()
            if escolha_aluno == "0":
                sair_sistema()
            elif escolha_aluno == "9":
                continue

            if not (escolha_aluno.isdigit() and int(escolha_aluno) in ids_alunos):
                print("\nID de aluno inválido.")
                pausar()
                continue

            nome_treino = input("Nome do treino (ex: Treino A - Peito e Tríceps): ").strip()
            objetivo = input("Objetivo (ex: Hipertrofia): ").strip()
            tipo = input("Tipo (ex: Musculação): ").strip()

            id_treino = criar_treino_para_aluno(id_professor, int(escolha_aluno), nome_treino, objetivo, tipo)
            if id_treino:
                print("\nTreino criado! Agora adicione os exercícios:")
                while True:
                    nome_ex = input("\nNome do exercício: ").strip()
                    grupo = input("Agrupamento muscular: ").strip()
                    if adicionar_exercicio_treino(id_treino, nome_ex, grupo):
                        print("Exercício adicionado!")

                    mais = input("Deseja adicionar outro exercício nesse treino? (S/N): ").strip().upper()
                    if mais != "S":
                        break
                print("\nTreino finalizado com sucesso!")
            pausar()

        elif opcao == "3":
            limpar_tela()
            print("=== TREINOS CRIADOS POR MIM ===")
            treinos = listar_treinos_professores(id_professor)
            if not treinos:
                print("Você ainda não criou nenhum treino.")
            else:
                for t in treinos:
                    print(f"ID Treino: {t[0]} | Treino: {t[1]} | Objetivo: {t[2]} | Aluno: {t[3]}")
            pausar()

        elif opcao == "4":
            limpar_tela()
            print("=== EXCLUIR TREINO ===")
            treinos = listar_treinos_professores(id_professor)
            if not treinos:
                print("Nenhum treino disponível para excluir.")
                pausar()
                continue

            for t in treinos:
                print(f"[{t[0]}] {t[1]} - Aluno: {t[3]}")
            print("\n[9] Voltar | [0] Sair do sistema")

            escolha = input("\nDigite o ID do treino que deseja excluir: ").strip()
            if escolha == "0":
                sair_sistema()
            elif escolha == "9":
                continue

            if escolha.isdigit() and deletar_treino(int(escolha), id_professor):
                print("\nTreino excluído com sucesso!")
            else:
                print("\nNão foi possível excluir o treino.")
            pausar()

        else:
            print("\nOpção inválida.")
            pausar()


def fluxo_professor():
    while True:
        limpar_tela()
        print("=========================================")
        print(" ACESSO RESTRITO - PROFESSORES")
        print("=========================================")
        print("[9] Voltar | [0] Sair do sistema")
        senha = input("\nDigite a senha de acesso dos professores: ").strip()

        if senha == "0":
            sair_sistema()
        elif senha == "9":
            return
        elif verificar_senha_mestra(senha):
            break
        else:
            print("\nSenha incorreta!")
            pausar()

    while True:
        limpar_tela()
        print("=========================================")
        print(" MENU DO PROFESSOR")
        print("=========================================")
        print("[1] Já possuo cadastro (Entrar)")
        print("[2] Criar novo cadastro")
        print("[9] Voltar")
        print("[0] Sair do sistema")
        print("=========================================")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            sair_sistema()
        elif opcao == "9":
            return
        elif opcao == "1":
            limpar_tela()
            print("=== LOGIN DO PROFESSOR ===")
            print("(Digite 9 no e-mail para voltar ou 0 para sair)\n")
            email = input("E-mail: ").strip()
            if email == "0":
                sair_sistema()
            elif email == "9":
                continue

            cpf = input("CPF: ").strip()
            prof = login_professor(email, cpf)
            if prof:
                menu_professor_logado(prof)
            else:
                print("\nE-mail ou CPF não encontrados.")
                pausar()

        elif opcao == "2":
            limpar_tela()
            print("=== CADASTRO DE PROFESSOR ===")
            print("(Digite 9 no nome para voltar ou 0 para sair)\n")
            nome = input("Nome completo: ").strip()
            if nome == "0":
                sair_sistema()
            elif nome == "9":
                continue

            telefone = input("Telefone: ").strip()
            especialidade = input("Especialidade: ").strip()
            cpf = input("CPF: ").strip()
            email = input("E-mail: ").strip()
            endereco = input("Endereço: ").strip()
            try:
                salario = float(input("Salário: ").strip().replace(",", "."))
            except ValueError:
                print("\nSalário inválido. Digite apenas números.")
                pausar()
                continue

            prof = cadastrar_professor(nome, telefone, especialidade, cpf, email, endereco, salario)
            if prof:
                print("\nProfessor cadastrado com sucesso!")
                pausar()
                menu_professor_logado(prof)
            else:
                pausar()
        else:
            print("\nOpção inválida.")
            pausar()


# ==========================================
# MENU PRINCIPAL
# ==========================================
def menu_principal():
    while True:
        limpar_tela()
        print("=========================================")
        print(" SISTEMA DE GESTÃO - ACADEMIA")
        print("=========================================")
        print("[1] Aluno")
        print("[2] Professor")
        print("[0] Sair do sistema")
        print("=========================================")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            fluxo_aluno()
        elif opcao == "2":
            fluxo_professor()
        elif opcao == "0":
            sair_sistema()
        else:
            print("\nOpção inválida.")
            pausar()


if __name__ == "__main__":
    menu_principal()
# ============================================================
# AV1 Prática - Sistema de Cadastro de Alunos
# Lógica de Programação - 1ª Série EM - 4º Bimestre - 2026
# Estrutura de dados: lista de dicionários
# Chaves de cada aluno: matricula (única), nome, turma, media
# ============================================================


def exibir_menu():
    """Mostra as opções do menu na tela."""
    print("\n===== CADASTRO DE ALUNOS =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Buscar aluno")
    print("4 - Remover aluno")
    print("5 - Sair")


def ler_inteiro(mensagem):
    """Pede um número inteiro e repete até o usuário digitar um valor válido."""
    while True:
        texto = input(mensagem).strip()
        if texto.isdigit():
            return int(texto)
        print("Entrada inválida! Digite apenas números inteiros.")


def ler_media(mensagem):
    """Pede uma média entre 0 e 10 e repete até ser válida."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")  # aceita vírgula
        try:
            media = float(texto)
            if 0 <= media <= 10:
                return media
            print("A média deve estar entre 0 e 10.")
        except ValueError:
            print("Entrada inválida! Digite um número (ex.: 7.5).")


def ler_texto(mensagem):
    """Pede um texto e não aceita campo vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("O campo não pode ficar vazio.")


def buscar_por_matricula(lista, matricula):
    """
    Busca sequencial pela matrícula.
    Retorna uma tupla: (índice encontrado ou -1, quantidade de comparações).
    """
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i]["matricula"] == matricula:
            return i, comparacoes  # encontrou: devolve a posição
    return -1, comparacoes  # percorreu tudo e não achou


def buscar_por_nome(lista, nome):
    """
    Busca sequencial pelo nome (ignora maiúsculas/minúsculas).
    Retorna uma tupla: (índice encontrado ou -1, quantidade de comparações).
    """
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i]["nome"].lower() == nome.lower():
            return i, comparacoes
    return -1, comparacoes


def exibir_aluno(aluno):
    """Mostra a ficha de um único aluno."""
    print(f"  Matrícula: {aluno['matricula']}")
    print(f"  Nome     : {aluno['nome']}")
    print(f"  Turma    : {aluno['turma']}")
    print(f"  Média    : {aluno['media']:.1f}")


def cadastrar(lista):
    """Cadastra um novo aluno e adiciona na lista com append()."""
    print("\n--- Cadastrar aluno ---")
    matricula = ler_inteiro("Matrícula (apenas números): ")

    # A matrícula é o identificador único: não pode repetir
    indice, _ = buscar_por_matricula(lista, matricula)
    if indice != -1:
        print("Já existe um aluno com essa matrícula! Cadastro cancelado.")
        return

    nome = ler_texto("Nome: ")
    turma = ler_texto("Turma (ex.: 1A): ").upper()
    media = ler_media("Média (0 a 10): ")

    novo_aluno = {
        "matricula": matricula,
        "nome": nome,
        "turma": turma,
        "media": media,
    }
    lista.append(novo_aluno)
    print("Aluno cadastrado com sucesso!")


def listar(lista):
    """Lista todos os alunos em formato de tabela."""
    print("\n--- Lista de alunos ---")
    if len(lista) == 0:  # tratamento de lista vazia
        print("Nenhum aluno cadastrado.")
        return

    print(f"{'Matrícula':<10} {'Nome':<25} {'Turma':<6} {'Média':>5}")
    print("-" * 49)
    for aluno in lista:
        print(f"{aluno['matricula']:<10} {aluno['nome']:<25} "
              f"{aluno['turma']:<6} {aluno['media']:>5.1f}")
    print(f"\nTotal: {len(lista)} aluno(s)")


def buscar(lista):
    """Busca um aluno por matrícula ou por nome."""
    print("\n--- Buscar aluno ---")
    if len(lista) == 0:
        print("Nenhum aluno cadastrado para buscar.")
        return

    print("1 - Buscar por matrícula")
    print("2 - Buscar por nome")
    opcao = input("Escolha: ").strip()

    if opcao == "1":
        matricula = ler_inteiro("Digite a matrícula: ")
        indice, comparacoes = buscar_por_matricula(lista, matricula)
    elif opcao == "2":
        nome = ler_texto("Digite o nome completo: ")
        indice, comparacoes = buscar_por_nome(lista, nome)
    else:
        print("Opção inválida!")
        return

    if indice != -1:
        print("\nAluno ENCONTRADO:")
        exibir_aluno(lista[indice])
    else:
        print("\nAluno NÃO encontrado.")
    print(f"(Comparações feitas: {comparacoes})")


def remover(lista):
    """Remove um aluno pela matrícula usando pop()."""
    print("\n--- Remover aluno ---")
    if len(lista) == 0:
        print("Nenhum aluno cadastrado para remover.")
        return

    matricula = ler_inteiro("Matrícula do aluno a remover: ")
    indice, _ = buscar_por_matricula(lista, matricula)

    if indice == -1:
        print("Aluno não encontrado. Nada foi removido.")
        return

    # pop(indice) remove pela posição e devolve o item removido
    removido = lista.pop(indice)
    print(f"Aluno '{removido['nome']}' removido com sucesso!")


def main():
    """Função principal: guarda a lista e repete o menu até o usuário sair."""
    # Registros pré-cadastrados para facilitar a demonstração
    alunos = [
        {"matricula": 1001, "nome": "luiz miguel", "turma": "1A", "media": 8.5},
        {"matricula": 1002, "nome": "sophia dias", "turma": "1A", "media": 6.0},
        {"matricula": 1003, "nome": "anilcão", "turma": "1B", "media": 9.2},
    ]

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar(alunos)
        elif opcao == "2":
            listar(alunos)
        elif opcao == "3":
            buscar(alunos)
        elif opcao == "4":
            remover(alunos)
        elif opcao == "5":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida! Escolha um número de 1 a 5.")


main()

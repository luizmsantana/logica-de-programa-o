
# Mostra o menu principal do sistema
def exibir_menu():
    print("\n===== CADASTRO DE ALUNOS =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Buscar aluno")
    print("4 - Remover aluno")
    print("5 - Sair")


# Pede um número inteiro ao usuário
def ler_inteiro(mensagem):
    while True:  # Repete até receber um valor válido
        texto = input(mensagem).strip()

        if texto.isdigit():  # Verifica se digitou apenas números
            return int(texto)  # Transforma o texto em inteiro

        print("Entrada inválida! Digite apenas números inteiros.")


# Pede a média do aluno, aceitando valores de 0 até 10
def ler_media(mensagem):
    while True:
        texto = input(mensagem).strip().replace(",", ".")

        try:
            media = float(texto)  # Transforma o valor em número decimal

            if 0 <= media <= 10:  # Verifica se a média é válida
                return media

            print("A média deve estar entre 0 e 10.")

        except ValueError:  # Acontece quando o valor não é um número
            print("Entrada inválida! Digite um número (ex.: 7.5).")


# Pede um texto e impede que o usuário deixe vazio
def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto != "":
            return texto

        print("O campo não pode ficar vazio.")


# Procura um aluno pela matrícula
def buscar_por_matricula(lista, matricula):
    comparacoes = 0  # Conta quantas vezes comparou

    # Percorre todos os alunos da lista
    for i in range(len(lista)):
        comparacoes += 1

        # Verifica se a matrícula é igual à procurada
        if lista[i]["matricula"] == matricula:
            return i, comparacoes  # Retorna a posição e as comparações

    return -1, comparacoes  # -1 significa que não encontrou


# Procura um aluno pelo nome
def buscar_por_nome(lista, nome):
    comparacoes = 0

    for i in range(len(lista)):
        comparacoes += 1

        # lower() transforma as letras em minúsculas
        # Assim, não importa se o nome foi digitado com maiúsculas
        if lista[i]["nome"].lower() == nome.lower():
            return i, comparacoes

    return -1, comparacoes


# Mostra os dados de um aluno
def exibir_aluno(aluno):
    print(f"  Matrícula: {aluno['matricula']}")
    print(f"  Nome     : {aluno['nome']}")
    print(f"  Turma    : {aluno['turma']}")
    print(f"  Média    : {aluno['media']:.1f}")


# Cadastra um novo aluno na lista
def cadastrar(lista):
    print("\n--- Cadastrar aluno ---")

    # Pede a matrícula
    matricula = ler_inteiro("Matrícula (apenas números): ")

    # Verifica se já existe essa matrícula
    indice, _ = buscar_por_matricula(lista, matricula)

    if indice != -1:
        print("Já existe um aluno com essa matrícula! Cadastro cancelado.")
        return  # Encerra o cadastro

    # Pede os outros dados do aluno
    nome = ler_texto("Nome: ")
    turma = ler_texto("Turma (ex.: 1A): ").upper()
    media = ler_media("Média (0 a 10): ")

    # Cria um dicionário com os dados do aluno
    novo_aluno = {
        "matricula": matricula,
        "nome": nome,
        "turma": turma,
        "media": media,
    }

    lista.append(novo_aluno)  # Adiciona o aluno na lista

    print("Aluno cadastrado com sucesso!")


# Mostra todos os alunos cadastrados
def listar(lista):
    print("\n--- Lista de alunos ---")

    # Verifica se a lista está vazia
    if len(lista) == 0:
        print("Nenhum aluno cadastrado.")
        return

    # Mostra o cabeçalho da tabela
    print(f"{'Matrícula':<10} {'Nome':<25} {'Turma':<6} {'Média':>5}")
    print("-" * 49)

    # Percorre a lista e mostra cada aluno
    for aluno in lista:
        print(f"{aluno['matricula']:<10} {aluno['nome']:<25} "
              f"{aluno['turma']:<6} {aluno['media']:>5.1f}")

    # Mostra a quantidade de alunos
    print(f"\nTotal: {len(lista)} aluno(s)")


# Permite procurar um aluno pelo nome ou matrícula
def buscar(lista):
    print("\n--- Buscar aluno ---")

    # Verifica se existe algum aluno cadastrado
    if len(lista) == 0:
        print("Nenhum aluno cadastrado para buscar.")
        return

    print("1 - Buscar por matrícula")
    print("2 - Buscar por nome")

    opcao = input("Escolha: ").strip()

    # Busca pela matrícula
    if opcao == "1":
        matricula = ler_inteiro("Digite a matrícula: ")
        indice, comparacoes = buscar_por_matricula(lista, matricula)

    # Busca pelo nome
    elif opcao == "2":
        nome = ler_texto("Digite o nome completo: ")
        indice, comparacoes = buscar_por_nome(lista, nome)

    else:
        print("Opção inválida!")
        return

    # Verifica se o aluno foi encontrado
    if indice != -1:
        print("\nAluno ENCONTRADO:")
        exibir_aluno(lista[indice])  # Mostra os dados do aluno
    else:
        print("\nAluno NÃO encontrado.")

    # Mostra quantas comparações foram realizadas
    print(f"(Comparações feitas: {comparacoes})")


# Remove um aluno usando a matrícula
def remover(lista):
    print("\n--- Remover aluno ---")

    # Verifica se a lista está vazia
    if len(lista) == 0:
        print("Nenhum aluno cadastrado para remover.")
        return

    matricula = ler_inteiro("Matrícula do aluno a remover: ")

    # Procura a posição do aluno na lista
    indice, _ = buscar_por_matricula(lista, matricula)

    if indice == -1:
        print("Aluno não encontrado. Nada foi removido.")
        return

    # Remove o aluno da lista usando sua posição
    removido = lista.pop(indice)

    print(f"Aluno '{removido['nome']}' removido com sucesso!")


# Função principal do programa
def main():

    # Cria uma lista com três alunos já cadastrados
    alunos = [
        {"matricula": 1001, "nome": "luiz miguel", "turma": "1A", "media": 8.5},
        {"matricula": 1002, "nome": "sophia dias", "turma": "1A", "media": 6.0},
        {"matricula": 1003, "nome": "anilcão", "turma": "1B", "media": 9.2},
    ]

    # Mantém o menu funcionando até o usuário escolher sair
    while True:
        exibir_menu()

        opcao = input("Escolha uma opção: ").strip()

        # Executa a função de acordo com a opção escolhida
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
            break  # Interrompe o while e encerra o programa

        else:
            print("Opção inválida! Escolha um número de 1 a 5.")


# Inicia o programa chamando a função principal
main()

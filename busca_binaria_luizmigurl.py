
# Lista de números em ordem crescente
numeros = [2, 5, 8, 12, 16, 23, 38, 45, 56, 67, 72, 81, 89, 94, 99]

# Pede o número que deseja procurar
busca = int(input("Digite o número que deseja procurar: "))

inicio = 0
fim = len(numeros) - 1
comparacoes = 0
encontrado = False

# Repete a busca enquanto houver números para verificar
while inicio <= fim:

    # Calcula o meio da lista
    meio = (inicio + fim) // 2
    comparacoes += 1

    # Verifica se encontrou o número
    if numeros[meio] == busca:
        encontrado = True
        break

    # Procura na metade direita
    elif busca > numeros[meio]:
        inicio = meio + 1

    # Procura na metade esquerda
    else:
        fim = meio - 1

# Mostra o resultado da busca
if encontrado:
    print("Número encontrado no índice:", meio)
else:
    print("Número não encontrado.")

# Mostra o total de comparações
print("Total de comparações:", comparacoes)

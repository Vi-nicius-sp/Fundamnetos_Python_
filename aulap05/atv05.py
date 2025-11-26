''' #ex1
print(" Progrma de Classificação de Númerica:")
num = int(input("Digite um número de 1 à 5: "))
match num:
    case 1:
        print(f'Voce escolheu Um')
    case 2:
        print(f'Voce escolheu Dois')
    case 3:
        print(f'Voce escolheu Três')
    case 4:
        print(f'Voce escolheu Quatro')
    case 5:
        print(f'Voce escolheu Cinco')
    case _:
        print(f'Voce escolheu um número fora do intervalo')
print()
#ex2
print("Calculadora com menu de operações")

n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
op = input("   + Soma \n   - Subtração \n   * Multiplicação \n   / Divisão \n Q para sair \nEscolha qual operação deseja execultar: ")

match op:
    case "+":
        print(f'{n1} + {n2} = ', n1+n2)
    case "-":
        print(f'{n1} - {n2} = ', n1-n2)
    case "*":
        print(f'{n1} x {n2} = ', n1*n2)
    case "/":
        if n2==0:
            print("Erro: impossivel dividir por zero.")
        else:
            print(f'{n1} / {n2} = ', n1/n2)
    case "Q" | "q":
        print("Saindo do Menu...")
    case _:
        print("Opção ínvalida !!")
print()
#ex3
print("Programa número 3 ")
meses_por_ordem = {
    1: "Janeiro",
    2: "Fevereiro",
    3: "Março",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro"
}
print('Mesês do ano ', meses_por_ordem)
mes = int(input("Insira o número de um mês do Ano: "))

match mes:
    case 1 | 2 | 3:  
        print("Você está no Verão")
    case 4|5|6:
        print("Você está no Outono ")
    case 7|8|9 :
        print("Você está noinverno")
    case 10|11|12 :
        print("Você está na Primavera" )
    case _:
        print("Opção Invalida") 
print()

#ex4
print("Programa de Lista de compras.")
print()

listaCompras = []

while True:
    produtos = input("Insira o nome do produto ou (digite 'fim', para encerrar a lista de compras):\n ")
    if  produtos.lower() == 'fim':
        break
    listaCompras.append(produtos)

print("\n lista de Compras:")
for prod in listaCompras:
    print(" - ",prod)
print()

#ex5
print("Programa de lista de numeros.(sem repetiçõs)")
print()

lista = [1, 2, 2, 3, 1, 4]
sem_repetidos = []

for item in lista:
    if item not in sem_repetidos:
        sem_repetidos.append(item)

print(sem_repetidos)

        # Com base no codigo que não perite repetições, fiz esse que exige a entra sem repetições

numeros = []
while len(numeros) <10:
    var = input("Digite o número: ")
    if not var.isdigit(): # .isdigit() é usado pra garantir que o valor é um número inteiro.
        print("Digite somente números inteiros, por favor.")
        continue #
    numero = int(var)
    if numero in numeros:
        print("Número repetido! Digite outro.")
        continue 
    numeros.append(numero)
    print("O número foi adicionado a lista")

print("\nLista dos 10 números (não repetidos) digitados:")
print(numeros)
print()

#ex6
print("===== PROGRAMA DE NOTAS =====")
print()

notas = []

for i in range(10):
    while True:
        print("Por favor, digite somente números de 1 à 10..")
        nota = float(input(f"\nDigite a {i+1}º Nota: "))
        if 0<=nota<=10:
            notas.append(nota)
            break
        else:
            print("\nErro: A nota tem que ser um número de 1 a 10, tente novamente.")

media = sum(notas) / len(notas)
maiorNota = max(notas)
menorNota = min(notas)

print("\n---------- RESULTADOS DAS NOTAS ----------")
print(f"Notas: {notas}")
print(f"Média das Notas: {media:.2f}")
print(f"Maior Nota: {maiorNota}")
print(f"Menor Nota: {menorNota}")
print("----------------------------------------------")
print()

#ex7
print("===== CORES FAVORITAS =====")

cores = ("vermelho", "preto", "azul", "branco", "verde")

print(f"Todas as Cores: {cores}")
print(f"Primeira cor: {cores[0]}")
print("Três últimas cores: {cores[-3]}")
print("============================")

if "azul" in cores:
    print("A cor 'azul' está na tupla !!")
else:
    print("A cor 'azul' não está na tupla...")
print()

print("===== CADASTRO DE PESSOA =====")

pessoa = {
    "nome" : input("Insira seu nome: "),
    "idade" : int(input("Insira sua idade: ")),
    "cidade" : input("Digite o nome da sua cidade: ")
}

print("\n=====  DADOS CADASTRADOS =====")
print(f"Nome: {pessoa['nome']}")
print(f"Nome: {pessoa['idade']} anos")
print(f"Nome: {pessoa['cidade']}")
print("================================")
print()

print("===== AGENDA DE CONTATOS=====")
agenda = {}

def adicionarContato(agenda):
    nome = input("Digite seu nome: ").strip().title()
    if not nome:
        print("Nome inválido.")
        return
    telefone = input("Digite o Telefone: ").strip()
    if not telefone:
        print ("Telefone Invalido.")
        return
    if nome in agenda:
        confirma = input(f"o contato '{nome}' já exite. Deseja sobrescrever? (S/N)").strip()
        if confirma != "s" or confirma != "S":
            print("Contato '{nome}' Salvo com sucesso.")
            return
    agenda[nome] = telefone
    print(f"Contato '{nome}' salvo com sucesso.")

def consultarContato(agenda):
    nome = input("Digite o nome que deseja consultar: ").strip().title()
    if not nome:
        print("Nome inválido.")
        return
    telefone = agenda.get(nome)
    if telefone:
        print(f"{nome}: {telefone}")
    else:
        print("contato não encontrado.")

def exibirContatos(agenda):
    if not agenda:
        print("Nenhum contato cadastrado ainda.")
    print("\n===== LISTA DE CONTATOS =====")
    for nome in sorted(agenda.keys()):
        print(f"{nome}: {agenda[nome]}")
    print("===============================")

def editarContato(agenda):
    nome = input("Digite o nome do contato que deseja editar: ").strip().title()
    if not nome:
        print("Nome inválido.")
        return
    if nome not in agenda:
        print("Telefone inválidado. Operação cancelada.")
        return
    novoTelefone = input(f"Digite o novo telefone para {nome} (atual: {agenda[nome]}): ").strip()
    if not novoTelefone:
        print("Telefone inválido. Operação cancelada.")
        return
    agenda[nome] = novoTelefone
    print(f"Telefone de '{nome}' atualizado.")

def excluirContato(agenda):
    nome = input("Digite o nome do contato que deseja excluir: ").strip().title()
    if not nome:
        print("Nome inválido.")
        return
    if nome not in agenda:
        print("Contato não encontrado.")
        return
    confirma = input(f"o contato tem certeza que deseja excluir '{nome}'? (S/N)").strip()
    if confirma == "s" | confirma == "s":
        del agenda[nome]
        print(f"Contato '{nome}' excluido.")
    else: 
        print("Exclusão Cancelada.")

def menu():
    print("\n ----- Menu -----")
    print("1 - Adicionar ou Atualizar contato")
    print("2 - Consultar contato")
    print("3 - Exibir todos os contatos")
    print("4 - Editar contato")
    print("5 - Excluir contato")
    print("6 - Sair")
    return input("Escolha uma opção: "). strip()

def main():
    print("===== AGENDA DE CONTATOS =====")
    agenda = {}

    while True:
        opcao = menu()

        match opcao:
            case "1":
                adicionarContato(agenda)
            case "2":
                consultarContato(agenda)
            case "3":
                exibirContatos(agenda)
            case "4":
                editarContato(agenda)
            case "5":
                excluirContato(agenda)
            case "6":
                print("Saindo da agenda... Até logo!")
                break
            case _:
                print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()
print()
'''
#extra
print("===== CONCEITO DE NOTA =====\n")
        #O try/except impede erro se o usuário digitar texto em vez de número.
try:
    nota = int(input("Digite uma nota de 0 a 10: "))

    match nota:
        case 10:
            print("Conceito: A+")
        case 9:
            print("Conceito: A")
        case 8:
            print("Conceito: B+")
        case 7:
            print("Conceito: B")
        case 6:
            print("Conceito: C")
        case 5:
            print("Conceito: D")
        case 0 | 1 | 2 | 3 | 4:
            print("Conceito: F")
        case _:
            print("Erro: a nota deve estar entre 0 e 10.")
except ValueError:
    print("⚠️ Entrada inválida! Digite apenas números inteiros.")

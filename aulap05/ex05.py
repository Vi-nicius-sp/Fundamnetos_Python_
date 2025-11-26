    # Laço de repetição Match case (substituição do Switch case)
# Exemplo a baixo:

'''
num = int(input("Digite um número de 1 à 5: "))

match num:
    case 1:
        print(f'Voce escolheu {num}')
    case 2:
        print(f'Voce escolheu {num}')
    case 3:
        print(f'Voce escolheu {num}')
    case 4:
        print(f'Voce escolheu {num}')
    case 5:
        print(f'Voce escolheu {num}')
    case _:
        print(f'Voce escolheu um número fora do intervalo')


estacao = input("   Pimavera \n   Verão \n   Outono \n   Inverno \n Insira uma das estação do ano: ")

match estacao:
    case "Verão" | "verão" | "Verao" | "verao": #Não é possivel usar o Or, tendo que se usar o | 
        print("Vai de Dezembro à Março ")
    case "Outono" | "outono":
        print("Vai de Março à Junho ")
    case "Inverno" | "inverno":
        print("Vai de Junho à Setembro")
    case "Primavera" | "primavera":
        print("Vai de Setembro à Dezembro" )
    case _:
        print("Sua escolha não é uma estação do ano") 
'''
'''
        #LISTA OU FAMOSO ARRAY
frutas = ["maçã","banana","laranja"]
print("A Lista de compras é ", frutas)
print()

    #Adiciona algo no Array
frutas.append("morango") # .append para adicionar algo no array, ele entra na como 4 item
print(frutas[3]) #Mostrando morango

frutas.insert(0,"manga") #.insert para adicionar em uma posição especifica
print(frutas[0])

    #Remove itens do array
frutas.remove("laranja") #remove itens especificos, pelo conteúdo
print(frutas)

frutas.pop() #remove o ultimo item
print(frutas)

frutas.pop(0) #Removendo de uma posição especifica
print(frutas)
'''

    #TUPLA - array que não pode ser alterado !!!!!

cores = ("Vermelho","azul","verde")

#jeitinho brasileiro (não recomendo, mais uso)

cores_lista = list(cores)
cores_lista.append("amarelo")
cores = tuple(cores_lista)

    # Dicionário ou Objeto

aluno = {
#   Chave : Valor
    "Nome":"Vini",
    "Idade": 18,
    "Curso": "Python"
}
print(aluno)
aluno["Nota"]=9.5 #Adicionando a Chave e o Valor
aluno["Nome"]="Vinicius" #alterando um valor
print(aluno)
    #Remove Dados do dicionario
del aluno["Curso"] #Remove a chave curso
nota = aluno.pop("nota") #Remove e retorna o valor da chave "Nota"
print(aluno)

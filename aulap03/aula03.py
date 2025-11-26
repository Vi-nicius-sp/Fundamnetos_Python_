#   LAÇOES DE REPETIÇÕES 

# WHILE - Repete um determinado comando enquanto a condição é verdadeira

'''
    #Faz o computador contar até 6
contador = 1

while contador <=5:
    print(contador)
    contador += 1

    #Entrada de senha até o usuario acertar a senha
senha_correta = "python123"
senha =""

while senha != senha_correta:
    print("Senha Incorreta")
    senha=input('Digite a senha correta.')

print("Senha Correta! Acesso Liberado :)")

    #Soma de números até o usuário digitar 0
soma = 0
numero = int(input("Digite um número: "))

while numero != 0:
    soma +=numero
    numero = int(input("Digite um número ou 0 para finalizar: "))

print(f"A soma total é {soma}")
'''

    # Jogo de Adivinhação

import random # Importando para o progrgrama a biblioteca de números Aleatórios

numero_secreto = random.randint(1,20)
tentativa = -1

while tentativa != numero_secreto:
    tentativa = int(input("Digite seu palpite: "))
    if tentativa < numero_secreto:
        print('Perto, digite um número pouco maior')
    elif tentativa > numero_secreto:
        print('Perto, digite um número pouco menor')

print("Parabéns, Você acertou o número secreto")
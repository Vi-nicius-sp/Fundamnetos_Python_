   # Programa de Tabuada
num1 = 0
num2 = 0
res = 0
num1 = int(input("Insira o número de qual tabuada quer: "))
while num2 < 11:
    res = num1 * num2
    print(f'{num1} X {num2} = {res}')
    num2 += 1
print()

    # Programa de Soma de Números Positivos
soma = 0
numero = int(input("Digite um número: "))

while numero >= -1 :
    soma +=numero
    numero = int(input("Digite um número ou 0 para finalizar: "))

print(f"A soma total é {soma}")

print()

    # Programa de Contagem de Números Pares

contadores_pares = 0

num = int(input("Digite um número (0 para sair): "))

while num != 0:
    if num % 2 == 0:
        contadores_pares += num
    num = int(input("Digite um número (0 parra sair): "))

print(f"A Soma dos numeros pares é {contadores_pares}")
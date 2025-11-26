    #lAÇO DE REPETIÇÃO: FOR

# Repete os números de 0 à 4 no limite de 5 espaços
print('Repete os números de 0 à 4 no limite de 5 espaços')
for i in range(5):
    print(i)

print()
# Repete os números de 1 à 7 no limte inicial de 1 e final de 6

print('Repete os números de 1 à 7 no limte inicial de 1 e final de 6')
for i in range(1,7):
    print(i)
print()

soma = int(input("Insira um numero: "))
for i in range(1,51):
    soma += i
print(f'A soma de 1 á 50 é: {soma}')
    #impressão de números em uma lista

print("Programa 1: impressão de números em uma lista ")
print()
for i in range(1,11):
    print(i)
print()

    #Tabuada
print("Programa 2: Tabuada em pyhton (array?)")
print()

n1 = int(input('digite qual tabuada gostaria de exibir: ... '))
n2 = 0

for n2 in range(1,11):
    print(f'{n1} x {n2} = ', n1*n2 )
print()


    #Soma de Elementos de uma Lista
print("Programa 3: Soma de elementos de um array")
print()

num1 = 0
num2 = 0

for num1 in range(5):
    num1 = int(input(f"Digite o número: "))
    num2 += num1
    print(f'{num2} + {num1} = {num2} ')
print()

    #Outra forma de fazer: 

print("Programa 3: Soma de elementos de um array")
print()
num1 = [2,4,6,8,10] 
num2 = 0 

for num1 in num1:
    num2 += num1
    print(f'{num2} + {num1} = {num2} ')
print()
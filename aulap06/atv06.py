x = int
y = int
z = int
    # Funções da calculador 

def soma(x,y):
    z = x + y
    return print(f"\nO Resultado é {z}")

def sub(x,y):
    z = x - y
    return print(f"\nO Resultado é {z}")

def mult(x,y):
    z = x * y
    return print(f"\nO Resultado é {z}")

def div(x, y):
    if y == 0:
        print('Operação inválida: Impossível dividir por zero.')
    else:
        z = x / y
        return  print(f"\nO Resultado é {z}")


print("Calculadora em python \n Digite os números...")


x = int(input("Primeiro número: "))
y = int(input("Segundo número: "))

print("\n +  (adição) \n   - (subtração)  \n * (mutiplicação)  \n  / (Divisão)\n") #Tabela de opções das operações.

op = input("Digite uma das operações acima (somente os simbolos):  ")

if op == "+":
    soma(x,y)
elif op == "-":
    sub(x,y)
elif op == "*":
    mult(x,y)
elif op == "/":
    div(x,y)
else:
    print("\nNão existe essa opção de operação")

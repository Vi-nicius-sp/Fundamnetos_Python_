print("Programa :  Verificação de Aprovação ")

nota = int(input("Insira a nota: "))
if nota >=7:
     print("Você foi aprovado.")
else:
    print("Você foi Reprovado.")
print('')

print("Programa : Identificador de Positivo ou negativo")
num = int(input("Digite um número: "))
if num < 0:
    print(f'{num} é um Numero Negativo.')
elif num > 0:
    print(f"{num} é um Número Positivo.")
else:
    print("{num} é zero ou numero inexitente")
print('')

print('Programa : Comparação de Números ')
num1 = int(input("Insira o Primeiro número: "))
num2 = int(input("Insira o Segundo número: "))
if num1 == num2:
    print(f" Os Números {num1} e {num2} são iguais")
elif num1 > num2:
    print(f"{num1} é maior que o {num2}")
else: 
    print(f"{num2} é maior que o {num1}")
print("")

print("Programa : Identificação de Par ou ímpar")

n = int(input("Digite um número inteiro: "))
if n % 2 == 0:
  print(f"O número {n} é par!")
else:
  print(f"O número {n} é ímpar!")
print('')

print("Programa :Verificando se a palavra é Python ")
text = input('Digite a palavra python.... ')

if text == 'Python' or text == "python":
    print(f"A Palavra {text} está certa !!")
else:
    print(f"A palavra {text}, não é a palvra Python.")
print('')

print("Programa : Média ponderada ")

nota_Final =  int(input("Digite sua nota final: "))
if nota_Final >= 7:
    print("Aluno Aprovado.")
elif nota_Final >4 and nota_Final <6 :
    print("Aluno de Recuperação.")
else :
    print("Reprovado.")
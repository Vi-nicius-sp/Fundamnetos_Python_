# Funções
''' 
def saudar():
    print("\nBem-Vindo ao SENAI Diadema!\n")

saudar()
'''

def calcularImposto(val):
    if val < 1000:
        imposto = val * 0.1
    elif val < 2000:
        imposto = val * 0.13
    else:
        imposto = val * 0.2
    return imposto

precoProd1 = 1500
precoProd2 = 3500

imposto_prod1 = calcularImposto(precoProd1)
imposto_prod2 = calcularImposto(precoProd2)

print(f"\nO imposto do produto 1 é de {imposto_prod1}")
print(f"\nO imposto do produto 2 é de {imposto_prod2}\n")
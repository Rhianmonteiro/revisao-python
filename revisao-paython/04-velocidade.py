import os 

os.system("cls")

velocidade = float(input("velocidade de carro: "))

if velocidade > 80:
    print("Multado")
else:
    print("Dentro do limite")
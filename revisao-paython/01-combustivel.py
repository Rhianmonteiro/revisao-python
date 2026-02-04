import os

#Limpando a tela
os.system("Cls")

#1 passo - Entrada de dados 
print("Exemplo 01 - Combustivel")

Km = float(input("Digite os KM percorrido: "))
litros = float(input("Digite os litros gastos: "))

#2 Passo - Processamento (Calculo)
consumo = km / litros

#3 Passo - saida 
print("Consumo: ", consumo, "km/l")

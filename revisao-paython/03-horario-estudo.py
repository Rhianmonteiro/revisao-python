import os

os.system("cls")

horas = float(input("quantas horas você estuda por dia"))

if horas < 2:
    print("Pouco estudo")
elif horas <= 4:
    print("Estudio médio")
else:
    print("Muito estudo")
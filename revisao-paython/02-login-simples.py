import os 
#Limpar a tela
os.system("Cls")

#1 Entrada de dados
print("Exemplo 02 - Login Simples")

usuario = input("Digite seu usuário:")
senha   = input ("Digite sua senha:")

#2 passo - verifique os dados 
if usuario == "admin" and senha == "123":
    print("Acesso liberado")
else:
    print("Acesso negado")

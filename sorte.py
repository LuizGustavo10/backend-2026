import random
import os
import sys
import time
import webbrowser

def sortear():
    opcoes = 6
    escolha = random.randint(1, opcoes)

    try:
        entrada = int(input(f"Escolha um número entre 1 e {opcoes}"))
        if entrada < 1 or entrada > opcoes:
            raise ValueError("Número fora do intervalo!")
            
    except ValueError as e:
        print(f"Entrada inválida: {e}. Tente Novamente! ")
        sortear()

    if entrada == escolha:
      
        print("Seu Pc será desligado agora! sente e chore!👻 ")
        time.sleep(3)
        if sys.platform == 'win32':
            os.system("shutdown /s /t 1")
            # os.system("shutdown /s /m 172.17.47.254 /t 30")
        elif sys.platform == 'linux' or sys.platform == 'linux2':
            os.system("shutdown now")
        elif sys.platform == 'darwin':
            os.system("shutdown -h now")
    else:
        print("Você está seguro, por enquanto 😒")
        sortear()
sortear()

def menu():
    print("\n Menu Principal")
    print("1 - Iniciar jogo")
    print("2 - Ver regras")
    print("3 - Sair")

    escolha = input("Escolha uma opção ")

    if escolha == '1':
        sortear()
    elif escolha == '2':
        print('Regras...')
    elif escolha == '3':
        print("Saindo do jogo, até mais! ")
    else:
        print("Opção inválida. tente novamente")

menu()

import random
import os
import time

computadores = [
    {"nome": "ana luiza", "ip": "172.17.47.63"},
    {"nome": "vinicius", "ip": "172.17.47.58"},
    {"nome": "Igor", "ip": "172.17.47.65"},
    {"nome": "allan", "ip": "172.17.47.64"},
    {"nome": "pedro", "ip": "172.17.47.23"},
    {"nome": "maraina", "ip": "172.17.47.60"},
    {"nome": "Ana g", "ip": "172.17.47.57"},
    {"nome": "rafa", "ip": "172.17.47.62"},
    {"nome": "José", "ip": "172.17.47.61"},
    {"nome": "Elias", "ip": "172.17.47.66"},
    {"nome": "João p", "ip": "172.17.47.59"},
    {"nome": "kaue", "ip": "172.17.47.67"},
    {"nome": "Maria", "ip": "172.17.47.69"},
]


def desligar_computador(ip):

    confirmacao = input(f"Autorizar desligamento de {ip}? (s/n): ")

    if confirmacao.lower() != "s":
        return False

    resultado = os.system(
        fr'shutdown /s /m \\{ip} /t 60'
    )

    return resultado == 0


def evento_aleatorio():

    participantes = computadores.copy()
    rodada = 1

    while len(participantes) > 1:

        print("\n=============================")
        print(f"RODADA {rodada}")
        print("=============================")

        print("\nParticipantes restantes:")

        for pc in participantes:
            print(pc["nome"], "-", pc["ip"])

        print("\nSorteando computador...")

        time.sleep(5)

        sorteado = random.choice(participantes)

        print("""
        👻 💀 👻
        """)

        print("Participante sorteado:", sorteado["nome"])
        print("IP:", sorteado["ip"])

        if desligar_computador(sorteado["ip"]):

            participantes.remove(sorteado)

            print("Participante eliminado!")
            print("Restam:", len(participantes))

            rodada += 1

            time.sleep(60)

        else:
            print("Desligamento cancelado ou não autorizado.")
            return

    ganhador = participantes[0]

    print("""
    =============================
          🏆 GANHADOR 🏆
    =============================
    """)

    print("Nome:", ganhador["nome"])
    print("IP:", ganhador["ip"])


def exibir_regras():

    print("""
    REGRAS DO JOGO

    1. Todos os computadores começam participando.
    2. Um computador será sorteado aleatoriamente.
    3. O desligamento precisa ser autorizado.
    4. O participante eliminado sai da lista.
    5. O último participante será o ganhador.
    """)


def menu_principal():

    while True:

        print("\n=============================")
        print("ROLETA DE COMPUTADORES")
        print("=============================")

        print("1. Iniciar jogo")
        print("2. Ver regras")
        print("3. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            evento_aleatorio()

        elif escolha == "2":
            exibir_regras()

        elif escolha == "3":
            print("Saindo do jogo!")
            break

        else:
            print("Opção inválida!")


print("Bem-vindo à Roleta de Computadores!")

menu_principal()
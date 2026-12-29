import os
import subprocess


import random

def titulo():
    print("="*30)
    print(f"{10*' '}Brasil em Jogo")
    print("="*30)

def limpar_tela():
    os.system("cls")

def menu():
    print("Escolha uma opção:")
    print("1. Jogar")
    print("2. Ver pontuação")
    print("3. Sair\n")
    c = int(input())
    return c

def placarDentoJogo(passo1 ,passo2):
    print("Casa do jogador 1 : {0}\n\nCasado jogador 2 : {1}".format(passo1,passo2))

def rolaDado(min ,max):
    d = int(random.randint(min,max))

    return d

def efeitoCasa(vC):
    if vC == 1:
        print(" ")

def inicioJogo() :

    passo1  = 0
    passo2  = 0

    while (passo1 or passo2) <25:
        p= rolaDado(1,6)
        passo1 += p
        placarDentoJogo(passo1,passo2)
        passo1 = efeitoCasa(passo1)


controle = 0

while controle != 3:
    titulo()
    controle = menu()

    if controle == 1:
        limpar_tela()
        inicioJogo ()

    elif controle == 2:
        limpar_tela()
        print("Verificando pontuação...")

    elif controle == 3:
        print("Saindo do jogo...")

    else:
        limpar_tela()
        print("Opção inválida. Tente novamente.\n")
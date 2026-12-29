import os
import subprocess
import time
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
    print("Casa do jogador 1 : {0}\n\nCasado jogador 2 : {1}\n".format(passo1,passo2))

def rolaDado(min ,max):
    reposta = "G"

    while(reposta.upper() != "D" ):     
        reposta = input("Digite D para rola do dado :")

        if(reposta.upper() != "D" ):
            print("Valor invalido\n")
        else:
            d = random.randint(min,max)

    return d

def efeitoCasa(valorCasa,jogado):
    retor=0
    if valorCasa == 1:
        print("Tomar um Chimarrão jogador {0},para esquentar no Rio Grande do Sul.".format(jogado) )

    elif valorCasa == 2:
        print("\n jogador {0} chegou ao Piauí .".format(jogado))
        print("\nAvance para Minas Gerais (5 casa ).\n")
        retor == 3

    elif valorCasa == 3:
        print("O Jogador {} Chegou a Goiás.Seu dado teve contato com césio-137".format(jogado))
        print("\nJogue um dado 3 lado(1 a 3) para tirar a radiação")
        retor = rolaDado(1,3)

    return retor

def inicioJogo():

    passo1  = int(0)
    passo2  = int(0)

    while passo1<25  and passo2<25:

        passo1 += rolaDado(1,6)
        placarDentoJogo(passo1,passo2) 
        time.sleep(1.5) 
        passo1 += efeitoCasa(passo1,1)
        placarDentoJogo(passo1,passo2)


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

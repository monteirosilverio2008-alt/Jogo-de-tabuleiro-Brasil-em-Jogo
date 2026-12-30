import os
import subprocess
import time
import random

def titulo():
    print("="*30)
    print(f"{10*' '}Brasil em Jogo")
    print("="*30)

def limparTela():
    os.system("cls" if os.name == "nt" else "clear")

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

def efeitoCasa(valorCasa,jogado,C):
    retor=0
    if valorCasa == 1:
        print("Tomar um Chimarrão jogador {0},para esquentar no Rio Grande do Sul.".format(jogado) )

    elif valorCasa == 2:
        print("\n jogador {0} chegou ao Piauí .".format(jogado))
        print("\nAvance para Minas Gerais (5 casa ).\n")
        retor = 3

    elif valorCasa == 3:
        print("O Jogador {} Chegou a Goiás.Seu dado teve contato com césio-137".format(jogado) )
        print("\nJogue um dado 3 lado(1 a 3) para tirar a radiação")
        retor = rolaDado(1,3)

    elif valorCasa == 4 :
        print("Jogador {} chegou à Paraíba, onde o sol nasce primeiro.".format(jogado) )
        print("\nVocê avançará 1 casa.")
        retor = 1

    elif valorCasa == 5:
        print("Jogador {} Chegou à terra do café e pão de queijo: Minas Gerais.".format(jogado) )
        print("\nJogue o dado novamente")
        retor=rolaDado(1,6)

    elif valorCasa == 6:
        print("Após Jogador {} Chegou em São Paulo e inalou muita fumaça.".format(jogado) ) 
        print("\nRetorne um número de casas aleatória(1d6)")
        retor = -(rolaDado(1,6))

    elif valorCasa == 7 and C == 1:
            print("Jogador {} Chegou ao Espírito Santo e foi ao show de rock do ROBERTO CARLOS.".fromat(jogado) )
            print("\nAgora fica um turno sem jogar.\n")

    elif valorCasa == 8:
            print("Parabéns, Jogador {} Chegou ao Paraná, onde fica a Usina Hidrelétrica de Itaipu.".format(jogado) )
            print("\nSe o dado ficar energizado, jogue uma rodada 1d12.")
            retor = (rolaDado(1,12))

    return retor

def inicioJogo():

    passo1  = int(0)
    passo2  = int(0)
    turnoPerdido = 0

    placarDentoJogo(passo1,passo2) 
    time.sleep(2)

    while passo1<25  and passo2<25:
        
            passo1 += rolaDado(1,6)
            placarDentoJogo(passo1,passo2) 
            
            limparTela()

            passo1 += efeitoCasa(passo1,1,turnoPerdido )
            placarDentoJogo(passo1,passo2)

            time.sleep(1.5)
            limparTela()
            #Efeito da casa 7
            if passo1 == 7 and turnoPerdido == 0:
                print("Você perdeu esta rodada!")
                turnoPerdido+=1
                time.sleep(1.5)

            elif turnoPerdido > 0:
                turnoPerdido-=1
            


controle = 0
limparTela()

while controle != 3:
    titulo()
    controle = menu()

    if controle == 1:
        limparTela()
        inicioJogo ()

    elif controle == 2:
        limparTela()
        print("Verificando pontuação...")

    elif controle == 3:
        print("Saindo do jogo...")

    else:
        limparTela()
        print("Opção inválida. Tente novamente.\n")

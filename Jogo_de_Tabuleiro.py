import os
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
    try:

        c = int(input())
        return c

    except ValueError:
        print("Digite apenas números!")
        return 0

def placarDentoJogo(passo1 ,passo2):
    print("Casa do jogador 1 : {0}\n\nCasado jogador 2 : {1}\n".format(passo1,passo2))

def rolaDado(min ,max):
    reposta = ""

    while(reposta.upper() != "D" ):     
        reposta = input("Digite D para rola do dado :")

        if(reposta.upper() != "D" ):
            print("Valor invalido\n")
        else:
            d = random.randint(min,max)

    print("Número sorteado: {}".format(d) )    
    return d

def efeitoCasa(valorCasa,jogado):
    retor=0
    if valorCasa == 1:
        print("Tomar um Chimarrão jogador {0},para esquentar no Rio Grande do Sul.".format(jogado) )

    elif valorCasa == 2:
        print("Jogador {0} chegou ao Piauí .".format(jogado))
        print("Avance para Minas Gerais (5 casa ).")
        retor = 3

    elif valorCasa == 3:
        print("O Jogador {} Chegou a Goiás.Seu dado teve contato com césio-137".format(jogado) )
        print("Jogue um dado 3 lado(1 a 3) para tirar a radiação")
        retor = rolaDado(1,3)

    elif valorCasa == 4 :
        print("Jogador {} chegou à Paraíba, onde o sol nasce primeiro.".format(jogado) )
        print("Você avançará 1 casa.")
        retor = 1

    elif valorCasa == 5:
        print("Jogador {} Chegou à terra do café e pão de queijo: Minas Gerais.".format(jogado) )
        print("Jogue o dado novamente")
        retor=rolaDado(1,6)

    elif valorCasa == 6:
        print("Após Jogador {} Chegou em São Paulo e inalou muita fumaça.".format(jogado) ) 
        print("Retorne um número de casas aleatória(1d6)")
        retor = -(rolaDado(1,6))

    #função separada

    elif valorCasa == 8:
        print("Parabéns, Jogador {} Chegou ao Paraná, onde fica a Usina Hidrelétrica de Itaipu.".format(jogado) )
        print("Se o dado ficar energizado, jogue uma rodada 1d12.")
        retor = (rolaDado(1,12))

    elif valorCasa == 9:
        print("Jogador {} chegou ao Mato Grosso.".format(jogado) )
        print("Avance para Rondônia(13).")
        retor = 3

    #trocar

    elif valorCasa == 11:
        print("Jogador {} Chegou ao Ceará. Sentiu o cheiro de churrasco no Rio Grande do Sul.".format(jogado) )
        print("Avance para Rondônia(13).")
        retor = 2

    elif valorCasa == 12:
        print("Jogador {} chegou ao Acre. “ERRO” essa área não existe.".format(jogado) )
        print("Volte 1 casa.")
        retor = -1            

    elif valorCasa == 13:
        print("Jogador {} Come muito churrasco.".format(jogado) )
        print("Volte 1 casa.")
        retor = -2   


    elif valorCasa == 14:
        print("Jogador {} Chegou ao maior de todos os estados.".format(jogado))
        print("Avance 3 casas.")
        retor = 3

    elif valorCasa == 15:
        print("Após dançar frevo de Pernambuco Jogador {}.".format(jogado) )
        print("Jogue o dado novamente")
        retor = rolaDado(1,6) 

    elif valorCasa == 16:
            print("Jogador {} chegou ao maior de todos os estados Amazônia.".format(jogado))
            print("Avance 3 casas.")
            retor = 3 

    elif valorCasa == 17:
        print("Jogador {} chegou a Alagoas .".format(jogado) )
        print("Com a corrente das águas, avance 5 casas.")
        retor = 5

    #18 Bahia

    elif valorCasa == 19:
        print("Kóva ha’e yvy indígena. Pesẽ ko’águi, peẽ macaw excremento, ha peju porãite Santa Catarina-pe.  ")
        print("(Tradução: “Esta é terra indígena. Saiam daqui, seus excrementos de macacos, e bem-vindos a Santa Catarina.)")
        print("Volte para casa")
        retor = -1

    elif valorCasa == 20:
        print("Jogador {} chegou ao Pará".format(jogado))
        print("Volte para o Amazonas(14).")
        retor = -6

    elif valorCasa == 21:
        print("Jogador {} chegou ao Piauí. ".format(jogado))
        print("Avance 1 casa.")
        retor = 1

    elif valorCasa == 22:
        print("Jogador {} chegou ao Maranhão, terra dos Lençóis Maranhenses. ".format(jogado))
        print("Avance 2 casas.")
        retor = 2

    elif valorCasa == 23:
        print("Jogador {} chegou ao Rondônia ,extremo norte do Brasil ".format(jogado))
        print("Jogue o dado novamente.")
        retor = rolaDado(1,6)

    #espera 2 truno
    
    elif valorCasa >= 25:
        print("{} Ganhou o jogo".format(jogado))

    time.sleep(1)
    return retor

def semJogarRoude(valorCasa,Jodador):
    if valorCasa == 7:

        print("Jogador Chegou ao Espírito Santo e foi ao show de rock do  Carlão Robertinho.")
        print("Agora fica um turno sem jogar.")

        return 1
    
    elif valorCasa ==24:
        print("Jogador {} Chegou a Sergipe, o estado que queria ser um jipe. ".format(Jodador))
        print("Por ele não ser um jipe, espere uma rodada.")
        
        return 2
    else:
        return 0




def inicioJogo():

    passo1  = 0
    passo2  = 0
    turnoPerdido = 0

    para1 = 0
    para2 = 0

    placarDentoJogo(passo1,passo2) 
    time.sleep(2)

    while passo1<25  and passo2<25:
        #Para reduzi
        if passo2 <25:
            if para1 > 0 :
                print("Jogador 1 perdeu este turno!")
                para1 -= 1

            else :
                passo1 += rolaDado(1,6)
                placarDentoJogo(passo1,passo2) 
        
                limparTela()
                if passo1 not in (7, 10, 18, 24):
                    passo1 += efeitoCasa(passo1,1)

                elif passo1 == 7 or passo1 == 24 :
                    para1= semJogarRoude(passo1,1)

                elif passo1 == 10: 
                    print("Jogador 2 Chegou ao Carnaval do Rio de Janeiro após tomar uma e convidar Jogador 1")
                    print("Trocar de lugar entre os jogadores.")

                    als = passo1
                    passo1 = passo2
                    passo2 = als
            
                elif passo1 == 18:
                    print("Jogador 1 Chegou à Bahia, Terra da arte.")
                    print("Por isso, cante ou volte duas casas.\n(S)Sim, eu canto(N)Não \n:")
                    R = input ()
            
                    if R.upper() == "S":
                        print("Pode continua")
                    elif R.upper() =="N":
                        print("Que pena")
                        passo1 -= 2
            
                    else:
                        print("Se escapou da Bahia e teve que ir para Minas Gerais.(5)")
                        passo1 = 5

            placarDentoJogo(passo1,passo2)

            time.sleep(1.5)
            limparTela()

        if passo2 < 25:
            if para2 > 0:
                print("Jogador 2 perdeu este turno!")
                para2 -= 1
        
            else:
                passo2 += rolaDado(1,6)
                placarDentoJogo(passo1,passo2) 
                
                limparTela()
                if passo2 not in (7, 10, 18, 24):
                    passo2 += efeitoCasa(passo2,2)
        
                elif passo2 == 7 or passo2 == 24 :
                    para2= semJogarRoude(passo2,2)

                elif passo2 == 10: 
                    print("Jogador 2 Chegou ao Carnaval do Rio de Janeiro após tomar uma e convidar Jogador 1")
                    print("Trocar de lugar entre os jogadores.")
                            
                    als = passo1
                    passo1 = passo2
                    passo2 = als

                elif passo2 == 18:
                    print("Jogador 2 Chegou à Bahia, Terra da arte.")
                    print("Por isso, cante ou volte duas casas.\n(S)Sim, eu canto(N)Não \n:")
                    R = input ()

                    if R.upper() == "S":
                        print("Pode continua")
                    elif R.upper() =="N":
                        print("Que pena")
                        passo2 -= 2

                    else:
                        print("Se escapou da Bahia e teve que ir para Minas Gerais.(5)")
                        passo2 = 5


            placarDentoJogo(passo1,passo2)    
            time.sleep(1.5)
            limparTela()

    if passo1 >= 25:
        print("Jogador 1 ganhou o jogo!")
        
    if passo2 >= 25:
        print("Jogador 2 ganhou o jogo!")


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

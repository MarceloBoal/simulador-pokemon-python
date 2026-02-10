import random
import sys

hp_016 = 20
atk_016 = 10
def_016 = 10
spatk_016 = 9
spdef_016 = 9
speed_016 = 12

hp_004 = 19
atk_004 = 11
def_004 = 10
spatk_004 = 12
spdef_004 = 11
speed_004 = 13
maxvida = 19

hp001 = 20
atk001 = 11
def001 = 11
spatk001 = 12
spdef001 = 12
speed001 = 10
maxvida001 = 20

hp007 = 20
atk007 = 10
def007 = 11
spatk007 = 12
spdef007 = 11
speed007 = 10
maxvida007 = 20

pocao = 1
pokebola = 5

pokemon = " "

#ataques pidgey: tackle(40) - gust(40) - growl(x0,33)

aleatorio = float(random.uniform(0.85, 1))
print("Você encontrou um Pokémon selvagem")

def Escolha_Pokemon():
    global pokemon
    print("Que Pokémon deseja usar?")
    print("1 - Charmander")
    print("2 - Squirtle")
    print("3 - Bulbassauro")
    player = int(input())
    if player == 1:
        pokemon = 'Charmander'
        return inicio()
    if player == 2:
        pokemon = 'Squirtle'
        return inicio()
    if player == 3:
        pokemon = 'Bulbassaur'
        return inicio()


def inicio():
    global pokemon
    print(f"O que seu {pokemon} vai fazer?")
    print("1 - Lutar")
    print("2 - Mochila")
    print("3 - Pokémon")
    print("4 - Correr")

    escolhainicio = int(input())
    if escolhainicio == 1:
         if escolhainicio == 'Charmander':
            return escolha_luta_Charmander()
         elif escolhainicio == 'Squirtle':
             return escolha_luta_Squirtle()
         elif escolhainicio == 'Bulbassauro':
             return escolha_luta_Bulbassaur()
    elif escolhainicio == 2:
        escolha_mochila()
    elif escolhainicio == 3:
        escolha_pokemon_Charmander()
    elif escolhainicio == 4:
        print("Você fugiu da batalha com êxito")
        sys.exit()
    else:
        return


def escolha_luta_Charmander():
        print("1 - Ember")
        print("2 - Scratch")
        print("3 - Growl")
        escolha1 = int(input())
        if escolha1 == 1:
            escolha_luta_ember()
        elif escolha1 == 2:
            escolha_luta_scratch()
        elif escolha1 == 3:
            escolha_luta_growl()
        else:
            inicio()

def escolha_luta_ember():
    global hp_004, hp_016, atk_004, atk_016, spatk_004, spatk_016, def_004, def_016, spdef_004, spdef_016, speed_004, speed_016
    aleatorioember = float(random.uniform(0.85, 1))
    print("O Pidgey tem %.2f de vida" %hp_016)
    print("Charmander usou Ember")
    ember1 = float(((((((2*5)/5)+2) * 40 * (spatk_004 / spdef_016)) / 50) + 2) * (1.5 * aleatorioember))
    ember2 = hp_016 - ember1
    hp_016 = ember2
    print("O pidgey tem %.2f de vida agora" %hp_016)
    if hp_016 <= 0:
       print("Você venceu!!")
    else:
        turno_inimigo()

def escolha_luta_scratch():
    global hp_004, hp_016, atk_004, atk_016, spatk_004, spatk_016, def_004, def_016, spdef_004, spdef_016, speed_004, speed_016
    aleatorioscratch = float(random.uniform(0.85, 1))

    print("O Pidgey tem %.2f de vida" %hp_016)
    print("Charmander usou Scratch")
    scratch1 = float(((((((2*5)/5)+2) * 40 * (atk_004 / def_016)) / 50) + 2) * (1 * aleatorioscratch))
    scratch2 = hp_016 - scratch1
    hp_016 = scratch2
    print("O pidgey tem %.2f de vida agora" %hp_016)
    if hp_016 <= 0:
       print("Você venceu!!")
       sys.exit()
    else:
        turno_inimigo()
        
def escolha_luta_growl():
    global hp_004, hp_016, atk_004, atk_016, spatk_004, spatk_016, def_004, def_016, spdef_004, spdef_016, speed_004, speed_016
    print("Charmander usou Growl")
    print("Pidgey tem %.2f de ataque" %atk_016)
    atk_016 = atk_016 - (atk_016 * 0.33)
    print("Pidgey tem %.2f de ataque" %atk_016)
    turno_inimigo()

    ############################################################################################

def escolha_luta_Squirtle():
    print("Que ataque seu Squirtle vai usar?")
    print("1 - Bubble")
    print("2 - Tackle")
    print("3 - Tail Whip")
    escolha1 = int(input())
    if escolha1 == 1:
        escolha_luta_bubble()
    elif escolha1 == 2:
        escolha_luta_tackle()
    elif escolha1 == 3:
        escolha_luta_tailwhip()

def escolha_luta_bubble():
    global hp001, hp_016, atk001, atk_016, def001, spatk_016, spatk001, def_016, spdef001 , spdef_016, speed001, speed_016
    aleatorioember = float(random.uniform(0.85, 1))
    print("O Pidgey tem %.2f de vida" %hp_016)
    print("Charmander usou Ember")
    ember1 = float(((((((2*5)/5)+2) * 40 * ( / spdef_016)) / 50) + 2) * (1.5 * aleatorioember))
    ember2 = hp_016 - ember1
    hp_016 = ember2
    print("O pidgey tem %.2f de vida agora" %hp_016)
    if hp_016 <= 0:
       print("Você venceu!!")
    else:
        turno_inimigo()


#######################################

def escolha_luta_Bulbassaur():
    print("ainda não tem nada aqui")
    return Escolha_Pokemon()


####################################################################################################################################

def escolha_mochila():
    global hp_004, pocao, pokebola, hp_016, pokemon
    print("Qual deseja utilizar?")
    print("1 - Poção")
    print("2 - Pokébola")
    print("3 - Voltar")
    escolhabag1 = int(input())

    if escolhabag1 == 1:
        global pokebola, pocao, hp_004
        if hp_004 + 20 > maxvida:
            hp_004 = maxvida
        else:
            hp_004 = hp_004 + 20
        pocao -= 1
        print("Você curou seu {pokemon}")
        return turno_inimigo()
    elif escolhabag1 == 2:
        captura = random.randint(1, 10)
        if captura >= 7:
            pokebola -= 1
            print("Parabéns, você capturou o Pidgey")
            sys.exit()
    elif escolhabag1 == 3:
        return inicio()
    
    ##################################################################################################################################

def escolha_pokemon_Charmander():
    global hp_004, hp_016, atk_004, atk_016, spatk_004, spatk_016, def_004, def_016, spdef_004, spdef_016, speed_004, speed_016
    escolhapokemon = print("Qual opção quer escolher?")
    print("1 - Sumário")
    print("2 - Movimentos")
    print("3 - Status")
    print("4 - Voltar")
    
    if escolhapokemon == 1:
        print("Charmander, o Pokémon Lagarto. \nCharmander prefere lugares quentes, diz-se que quando chove sai vapor de sua cauda")
    if escolhapokemon == 2:
        print("Ember - 40 BP \nScratch - 40 BP \nGrowl - Status \nMetal Claw - 50 BP")
    elif escolhapokemon == 3:
        print("HP: %f" %hp_004)
        print("Ataque: %f" %atk_004)
        print("Defesa: %f" %def_004)
        print("Ataque Especial: %f" %spatk_004)
        print("Defesa Especial: %f" %spdef_004)
        print("Velocidade %f" %speed_004)
    elif escolhapokemon == 4:
        return inicio()


####################################################################################################################################
def turno_inimigo():
    global hp_004, hp_016, atk_004, atk_016, spatk_004, spatk_016, def_004, def_016, spdef_004, spdef_016, speed_004, speed_016
    aleatoriotackle = float(random.uniform(0.85, 1))
    aleatoriogust = float(random.uniform(0.85, 1))

    ataque0016 = random.randint(1, 3)
    if ataque0016 == 1:
            print("O Charmander tem %.2f de vida" %hp_004)
            print("Pidgey usou Tackle")
            tackle1 = float((((((2*5)/5)+2) * 40 * (atk_016 / def_004)) / 50) + 2) * (1.5 * aleatoriotackle)
            tackle2 = hp_004 - tackle1
            hp_004 = tackle2
            print("O Charmander tem %.2f de vida" %hp_004)
            if hp_004 <= 0:
              print("Você perdeu")
              sys.exit()
            else:
               return inicio()
    elif ataque0016 == 2:
            print("O Charmander tem %.2f de vida" %hp_004)
            print("Pidgey usou Gust")
            gust1 = float(((((((2*5)/5)+2) * 40 * (spatk_016 / spdef_004)) / 50) + 2) * 1.5 * aleatoriogust)
            gust2 = hp_004 - gust1
            hp_004 = gust2
            print("O Charmander tem %.2f de vida" %hp_004)
            if hp_004 <= 0:
                print("Você perdeu :(")
                sys.exit()
            else:
                return inicio()
    elif ataque0016 == 3:
            print("O Charmander tem %.2f de ataque" %atk_004)
            print("Pidgey usou Growl")
            growl016 = atk_004 * 0.33
            atk_004 = atk_004 - growl016
            print("O ataque de charmander agora é %.2f" %atk_004)
            return inicio()


Escolha_Pokemon()




import random
import time

#Variables
hp = 100
ur_strength = 5
ur_defence = 5
gold = 20
soul_attack = 8
goblin_attack = 5
king_attack = 10
strenght_potion = 0
defence_potion = 1
health_potion = 0
soul_hp = 70
goblin_hp = 50
king_hp = 100
day = 1
run = 2
choice4 = ""
choice5 = ""
choice7 = ""
choice9 = ""
choice8 = 0
goblin_damage = 0
soul_damage = 0
king_damage = 0
s_use = 0
d_use = 0
h_use = 0
player_damage = 0
maks_hp = 100
intro_done = 0
live = 4
choice = ""



#menu
def menu():
    global choice
    print(f"                                                 Dungeons Secrets\n*Start 🎮                                                                                       Live:{live}\n*Shop🛍️\n*Credits\n*Guide📜                                                     ")
    choice = input("                                                 Type what you wanna do: ").strip().lower()

menu()


#functions
def shop():

    global gold, strenght_potion, defence_potion, health_potion, choice4

    choice4 = ""



    while choice4 != "x":
        print("                                                          Shop💰")
        print(f"*{gold} Golds")
        print("1|Strenght potion💪(Buff your attack %80): 20 gold(each)  ")
        print("2|Defence potion🛡️(Buff your defence %40) 5 gold(each)  ")
        print("3|Health potion❤️(İncrease your health 40 hp) 15 gold(each)  ")
        choice3 = int(input("Enter the number of potion you wanna buy: "))
        if choice3 == 1:
            if gold >= 20:
                gold -= 20
                strenght_potion += 1
                print("You have successfully purchased a Strenght potion")
                print(f"remaining gold *{gold}")
                time.sleep(2)
                choice4 = return_menu()
            else:
                print("You dont have enough gold ")
                print(f"your gold {gold}")
                choice4 = return_menu()
        elif choice3 == 2:
            if gold >= 5:
                gold -= 5
                defence_potion +=1
                print("You have successfully purchased a Defence potion")
                print(f"remaining gold {gold}")
                time.sleep(2)
                choice4 = return_menu()
            else:
                print("You dont have enough gold ")
                print(f"your gold {gold}")
                choice4 = return_menu()
        elif choice3 == 3:
            if gold >= 15:
                gold -= 15
                health_potion += 1
                print("You have successfully purchased a Health potion")
                print(f"remaining gold {gold}")
                time.sleep(2)
                choice4 = return_menu()
            else:
                print("You dont have enough gold ")
                print(f"your gold {gold}")
                choice4 = return_menu()


def return_menu():
     return input("İf you wanna return to menu type x for continue to purchase type s: ")


def battle_start():
    print(f"====================================\n       ⚔️BATTLE START ⚔️                              DAY {day}\n====================================")

def player():
    print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength}          /|\ \n\nDefence 🛡️: {ur_defence}         / \ ")

def enemies():
    global choice5
    choice5 = random.choice(["goblin","goblin","goblin","goblin","goblin","soul","soul","soul","king","king",])
    if choice5 == "goblin":
        print(f"{choice5.upper()}\n\nHP 💀:{goblin_hp}/100       👺\n\nATK ⚔️: {goblin_attack}          /|\ \n                   / \ ")
    elif choice5 == "soul":
        print(f"{choice5.upper()}\n\nHP 💀:{soul_hp}/100       (ಠ_ಠ)\n\nATK ⚔️: {soul_attack}          /|\ \n                   / | \ \n                     ^ ")
    elif choice5 == "king":
        print(f"{choice5.upper()}\n\nHP 💀:{king_hp}/100       🟢\n\nATK ⚔️: {king_attack}          /|\ \n                    / \ \n                     🗡️ ")



# enemy design
def king():
    global damage, s_use, d_use, h_use
    if s_use == 0 and d_use == 0 and h_use == 0:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength}          /|\ \n\nDefence 🛡️: {ur_defence}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{king_hp}/100       🟢\n\nATK ⚔️: {king_attack}          /|\ \n                    / \ \n                     🗡️")
    if s_use == 1:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength + ur_strength * 80 / 100}          /|\ \n\nDefence 🛡️: {ur_defence}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{king_hp}/100       🟢\n\nATK ⚔️: {king_attack}          /|\ \n                    / \ \n                     🗡️ ")
    elif d_use == 1:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength}          /|\ \n\nDefence 🛡️: {ur_defence + ur_defence * 40 / 100}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{king_hp}/100       🟢\n\nATK ⚔️: {king_attack}          /|\ \n                    / \ \n                     🗡️ ")



def soul():
    global damage, s_use, d_use, h_use
    if s_use == 0 and d_use == 0 and h_use == 0:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength}          /|\ \n\nDefence 🛡️: {ur_defence}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{soul_hp}/100       (ಠ_ಠ)\n\nATK ⚔️: {soul_attack}          /|\ \n                   / | \ \n                     ^ ")
    if s_use == 1:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength + ur_strength * 80 / 100}          /|\ \n\nDefence 🛡️: {ur_defence}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{soul_hp}/100       (ಠ_ಠ)\n\nATK ⚔️: {soul_attack}          /|\ \n                   / | \ \n                     ^ ")
    elif d_use == 1:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength}          /|\ \n\nDefence 🛡️: {ur_defence + ur_defence * 40 / 100}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{soul_hp}/100       (ಠ_ಠ)\n\nATK ⚔️: {soul_attack}          /|\ \n                   / | \ \n                     ^ ")


def goblin():
    global damage,s_use,d_use,h_use
    if s_use == 0 and d_use == 0 and h_use == 0:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength}          /|\ \n\nDefence 🛡️: {ur_defence}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{goblin_hp}/100       👺\n\nATK ⚔️: {goblin_attack}          /|\ \n                   / \ ")
    if s_use == 1:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength + ur_strength * 80 / 100}          /|\ \n\nDefence 🛡️: {ur_defence}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{goblin_hp}/100       👺\n\nATK ⚔️: {goblin_attack}          /|\ \n                   / \ ")
    elif d_use == 1:
        print(f"You\n\nHP ❤️: {hp}/100         O\n\nAttack ⚔️: {ur_strength}          /|\ \n\nDefence 🛡️: {ur_defence + ur_defence * 40 / 100}         / \ ")
        print("\n\n\n\n\n")
        print(f"{choice5.upper()}\n\nHP 💀:{goblin_hp}/100       👺\n\nATK ⚔️: {goblin_attack}          /|\ \n                   / \ ")



def intro():
    global choice
    print(
        "\n\n\n                                                      Dungeons Secrets\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
    time.sleep(2)
    print(
        "                         ██████╗ ██╗   ██╗███╗   ██╗ ██████╗ ███████╗ ██████╗ ███╗   ██╗\n                         ██╔══██╗██║   ██║████╗  ██║██╔════╝ ██╔════╝██╔═══██╗████╗  ██║\n                         ██║  ██║██║   ██║██╔██╗ ██║██║  ███╗█████╗  ██║   ██║██╔██╗ ██║\n                         ██║  ██║██║   ██║██║╚██╗██║██║   ██║██╔══╝  ██║   ██║██║╚██╗██║\n                         ██████╔╝╚██████╔╝██║ ╚████║╚██████╔╝███████╗╚██████╔╝██║ ╚████║\n                         ╚═════╝  ╚═════╝ ╚═╝  ╚═══╝ ╚═════╝ ╚══════╝ ╚═════╝ ╚═╝  ╚═══╝")
    time.sleep(2)
    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")



#blanks
def blanks_long():
    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")

def blanks_short():
    print("\n\n\n")




while True:
    if choice == "credits":
        intro_done = 0
        blanks_long()
        print("======================\n CREDITS\n======================\nGame Design & Programming\n→ Güney 🧠💻\n \n \nWorld Building\n→ Güney 📜✨\n \n \nCombat System\n→ Güney ⚔️\n \n \nDungeon & Enemy Design\n→ Güney 🧟‍♂️👑\n \n \n© 2025 - Dungeon Secrets")
        choice2 = input("İf you wanna return to main screen type yes: ").strip().lower()
        if choice2 == "yes":
            blanks_long()
            print(f"                                                 Dungeons Secrets\n*Start 🎮                                                                                       Live:{live}\n*Shop🛍️\n*Credits\n*Guide📜                                                     ")
            choice = input("                                                 Type what you wanna do: ").strip().lower()
    elif choice == "shop":
        intro_done = 0
        blanks_long()
        shop()
        if choice4 == "x":
            blanks_long()
            print(f"                                                 Dungeons Secrets\n*Start 🎮                                                                                       Live:{live}\n*Shop🛍️\n*Credits\n*Guide📜                                                     ")
            choice = input("                                                 Type what you wanna do: ").strip().lower()
    elif choice == "guide":
        intro_done = 0
        blanks_long()
        print("======================\n GUİDE\n======================\n*You cant finish dungeons secrets so try to play as much as you can without dying.\n*İf you die 4 times game will restart!!")
        choice10 = input("İf you wanna return to main screen type yes: ").strip().lower()
        if choice10 == "yes":
            blanks_long()
            print(f"                                                 Dungeons Secrets\n*Start 🎮                                                                                        Live:{live}\n*Shop🛍️\n*Credits\n*Guide📜                                                     ")
            choice = input("                                                 Type what you wanna do: ").strip().lower()
    elif choice == "start":
        if intro_done == 0:
            intro()
            intro_done = 1
        blanks_long()
        battle_start()
        time.sleep(1)
        player()
        time.sleep(1)
        print("\n\n\n\n")
        print("          VS...")
        time.sleep(2)
        enemies()
        if choice5 == "goblin":
            if day % 20 == 0:
                run += 2
                if run > 2:
                    run = 2
            choice9 = ""
            while goblin_hp > 0 and hp > 0:
                print("1)  Attack ⚔️")
                print("2)  Use Potion 🧪")
                print(f"3) Run 🏃{run} USABLE (You can only use 2 times every 10 day)")
                choice7 = int(input("Type (as a number): "))
                if choice7 == 1:
                    if s_use == 1:
                        ur_strength += ur_strength * 80 / 100
                        player_damage = ur_strength * random.randint(1, 3)
                        goblin_hp -= player_damage
                        s_use -= 1
                        ur_strength = 5
                    if s_use == 0:
                        player_damage = ur_strength * random.randint(1, 3)
                        goblin_hp -= player_damage
                    if goblin_hp < 0:
                        goblin_hp = 0
                    blanks_long()
                    goblin()
                    print("Goblin turn\n")
                    temp_defence = ur_defence
                    if d_use == 1:
                        temp_defence += temp_defence * 40 / 100
                        goblin_damage = goblin_attack * random.randint(1, 7) - temp_defence * 1.5
                        if goblin_damage < 0:
                            goblin_damage = 0
                    if d_use == 0:
                        goblin_damage = goblin_attack * random.randint(1, 7)
                    hp -= goblin_damage
                    if hp < 0:
                        hp = 0
                    d_use = 0

                    time.sleep(3)
                    if goblin_hp > 0:
                        blanks_long()
                        goblin()
                    elif goblin_hp <= 0:
                        print("GOBLİN DEAD!!!\n\n")
                elif choice7 == 2:
                    blanks_long()
                    print(f"1|Strenght potion💪(Buff your attack %80) {strenght_potion} ")
                    print(f"2|Defence potion🛡️(Buff your defence %40) {defence_potion}")
                    print(f"3|Health potion❤️(İncrease your health 40 hp) {health_potion}")
                    choice8 = int(input("Which one do you wanna use: "))
                    if choice8 == 1:
                        if strenght_potion == 0:
                            blanks_short()
                            print("You dont have strenght potions")
                            goblin()
                        else:
                            blanks_short()
                            print("You have successfuly use a strenght potion")
                            print("You have to attack after using a strenght potion")
                            strenght_potion -= 1
                            s_use += 1
                            goblin()
                    elif choice8 == 2:
                        if defence_potion == 0:
                            blanks_short()
                            print("You dont have defence potions")
                            goblin()
                        else:
                            blanks_short()
                            print("You have successfuly use a defence potion")
                            print(
                                "You have to attack after using a defence potion.Your Defence gonna increase next round ")
                            defence_potion -= 1
                            d_use += 1
                            goblin()
                    elif choice8 == 3:
                        if health_potion == 0:
                            blanks_short()
                            print("You dont have health potions")
                            goblin()
                        else:
                            blanks_short()
                            print("You have successfuly use a health potion")
                            print("You have to attack after using a health potion")
                            health_potion -= 1
                            hp += 40
                            if hp > maks_hp:
                                hp = maks_hp
                            goblin()
                elif choice7 == 3:
                    if run <= 0:
                        print("\n\n\nYou dont have run!")
                    if run > 0:
                        blanks_short()
                        print("You run away from goblin\n")
                        print("You couldnt get gold\n")
                        day += 1
                        run -= 1
                        choice = input(
                            "Return to main menu? (continue(g) / shop / menu): "
                        ).strip().lower()
                        if choice == "menu":
                            blanks_long()
                            menu()
                        if choice == "g":
                            choice = "start"
                            break
                if choice9 == "yes":
                    break
                if goblin_hp == 0 or hp == 0:
                    if goblin_hp == 0:
                        temp_gold = random.randint(1,10)
                        print(f"You get {temp_gold} gold")
                        gold += temp_gold
                        print(f"\n*Total gold {gold}")
                        day += 1
                        choice = input(
                            "Return to main menu? (continue(g) / shop / menu): "
                        ).strip().lower()
                        if choice == "menu":
                            blanks_long()
                            menu()
                        if choice == "g":
                            choice = "start"
                        break
                    if hp == 0:
                        live -= 1
                        day += 1
                        if live > 0:
                            print("You are dead")
                            choice = input(
                                "Return to main menu? (continue(g) / shop / menu): "
                            ).strip().lower()
                            if choice == "menu":
                                blanks_long()
                                menu()
                            if choice == "g":
                                choice = "start"
                            break
                        elif live == 0:
                            day = 1
                            run = 2
                            live = 4
                            strenght_potion = 0
                            defence_potion = 1
                            health_potion = 0
                            menu()
            goblin_hp = 50
            goblin_attack = 5
            hp = 100
            ur_strength = 5
            ur_defence = 5


        if choice5 == "soul":
            if day % 20 == 0:
                run += 2
                if run > 2:
                    run = 2
            choice9 = ""
            while soul_hp > 0 and hp > 0:
                print("1)  Attack ⚔️")
                print("2)  Use Potion 🧪")
                print(f"3) Run 🏃{run} USABLE (You can only use 2 times every 10 day)")
                choice7 = int(input("Type (as a number): "))
                if choice7 == 1:
                    if s_use == 1:
                        ur_strength += ur_strength * 80 / 100
                        player_damage = ur_strength * random.randint(1, 3)
                        soul_hp -= player_damage
                        s_use -= 1
                        ur_strength = 5
                    if s_use == 0:
                        player_damage = ur_strength * random.randint(1, 3)
                        soul_hp -= player_damage
                    if soul_hp < 0:
                        soul_hp = 0
                    blanks_long()
                    soul()
                    print("Soul turn\n")
                    temp_defence = ur_defence
                    if d_use == 1:
                        temp_defence += temp_defence * 40 / 100
                        soul_damage = soul_attack * random.randint(1, 7) - temp_defence * 1.5
                        if soul_damage < 0:
                            soul_damage = 0
                    if d_use == 0:
                        soul_damage = soul_attack * random.randint(1, 7)
                    hp -= soul_damage
                    if hp < 0:
                        hp = 0
                    d_use = 0
                    time.sleep(3)
                    if soul_hp > 0:
                        blanks_long()
                        soul()
                    elif soul_hp <= 0:
                        print("SOUL DEAD!!!\n\n")
                elif choice7 == 2:
                    blanks_long()
                    print(f"1|Strenght potion💪(Buff your attack %80) {strenght_potion} ")
                    print(f"2|Defence potion🛡️(Buff your defence %40) {defence_potion}")
                    print(f"3|Health potion❤️(İncrease your health 40 hp) {health_potion}")
                    choice8 = int(input("Which one do you wanna use: "))
                    if choice8 == 1:
                        if strenght_potion == 0:
                            blanks_short()
                            print("You dont have strenght potions")
                            soul()
                        else:
                            blanks_short()
                            print("You have successfuly use a strenght potion")
                            print("You have to attack after using a strenght potion")
                            strenght_potion -= 1
                            s_use += 1
                            soul()
                    elif choice8 == 2:
                        if defence_potion == 0:
                            blanks_short()
                            print("You dont have defence potions")
                            soul()
                        else:
                            blanks_short()
                            print("You have successfuly use a defence potion")
                            print("You have to attack after using a defence potion.Your Defence gonna increase next round ")
                            defence_potion -= 1
                            d_use += 1
                            soul()
                    elif choice8 == 3:
                        if health_potion == 0:
                            blanks_short()
                            print("You dont have health potions")
                            soul()
                        else:
                            blanks_short()
                            print("You have successfuly use a health potion")
                            print("You have to attack after using a health potion")
                            health_potion -= 1
                            hp += 40
                            if hp > maks_hp:
                                hp = maks_hp
                            soul()
                elif choice7 == 3:
                    if run <= 0:
                        print("\n\n\nYou dont have run!")
                    if run > 0:
                        blanks_short()
                        print("You run away from soul\n")
                        print("You couldnt get gold\n")
                        day += 1
                        run -= 1
                        choice = input(
                            "Return to main menu? (continue(g) / shop / menu): "
                        ).strip().lower()
                        if choice == "menu":
                            blanks_long()
                            menu()
                        if choice == "g":
                            choice = "start"
                        break
                if choice9 == "yes":
                    break
                if soul_hp == 0 or hp == 0:
                    if soul_hp == 0:
                        temp_gold = random.randint(5, 15)
                        print(f"You get {temp_gold} gold")
                        gold += temp_gold
                        print(f"\n*Total gold {gold}")
                        day += 1
                        choice = input(
                            "Return to main menu? (continue(g) / shop / menu): "
                        ).strip().lower()
                        if choice == "menu":
                            blanks_long()
                            menu()
                        if choice == "g":
                            choice = "start"
                        break
                    if hp == 0:
                        live -= 1
                        day += 1
                        if live > 0:
                            print("You are dead")
                            choice = input(
                                "Return to main menu? (continue(g) / shop / menu): "
                            ).strip().lower()
                            if choice == "menu":
                                blanks_long()
                                menu()
                            if choice == "g":
                                choice = "start"
                            break
                        elif live == 0:
                            day = 1
                            run = 2
                            live = 4
                            strenght_potion = 0
                            defence_potion = 1
                            health_potion = 0
                            menu()
            goblin_hp = 50
            goblin_attack = 5
            soul_hp = 70
            soul_attack = 8
            hp = 100
            ur_strength = 5
            ur_defence = 5


        if choice5 == "king":
            if day % 20 == 0:
                run += 2
                if run > 2:
                    run = 2
            choice9 = ""
            while king_hp > 0 and hp > 0:
                print("1)  Attack ⚔️")
                print("2)  Use Potion 🧪")
                print(f"3) Run 🏃{run} USABLE (You can only use 2 times every 10 day)")
                choice7 = int(input("Type (as a number): "))
                if choice7 == 1:
                    if s_use == 1:
                        ur_strength += ur_strength * 80 / 100
                        player_damage = ur_strength * random.randint(1, 3)
                        king_hp -= player_damage
                        s_use -= 1
                        ur_strength = 5
                    if s_use == 0:
                        player_damage = ur_strength * random.randint(1, 3)
                        king_hp -= player_damage
                    if king_hp < 0:
                        king_hp = 0
                    blanks_long()
                    king()
                    print("King turn\n")
                    temp_defence = ur_defence
                    if d_use == 1:
                        temp_defence += temp_defence * 40 / 100
                        king_damage = king_attack * random.randint(1, 7) - temp_defence * 1.5
                        if king_damage < 0:
                            king_damage = 0
                    if d_use == 0:
                        king_damage = king_attack * random.randint(1, 7)
                    hp -= king_damage
                    if hp < 0:
                        hp = 0
                    d_use = 0
                    time.sleep(3)
                    if king_hp > 0:
                        blanks_long()
                        king()
                    elif king_hp <= 0:
                        print("KİNG DEAD!!!\n\n")
                elif choice7 == 2:
                    blanks_long()
                    print(f"1|Strenght potion💪(Buff your attack %80) {strenght_potion} ")
                    print(f"2|Defence potion🛡️(Buff your defence %40) {defence_potion}")
                    print(f"3|Health potion❤️(İncrease your health 40 hp) {health_potion}")
                    choice8 = int(input("Which one do you wanna use: "))
                    if choice8 == 1:
                        if strenght_potion == 0:
                            blanks_short()
                            print("You dont have strenght potions")
                            king()
                        else:
                            blanks_short()
                            print("You have successfuly use a strenght potion")
                            print("You have to attack after using a strenght potion")
                            strenght_potion -= 1
                            s_use += 1
                            king()
                    elif choice8 == 2:
                        if defence_potion == 0:
                            blanks_short()
                            print("You dont have defence potions")
                            king()
                        else:
                            blanks_short()
                            print("You have successfuly use a defence potion")
                            print(
                                "You have to attack after using a defence potion.Your Defence gonna increase next round ")
                            defence_potion -= 1
                            d_use += 1
                            king()
                    elif choice8 == 3:
                        if health_potion == 0:
                            blanks_short()
                            print("You dont have health potions")
                            king()
                        else:
                            blanks_short()
                            print("You have successfuly use a health potion")
                            print("You have to attack after using a health potion")
                            health_potion -= 1
                            hp += 40
                            if hp > maks_hp:
                                hp = maks_hp
                            king()
                elif choice7 == 3:
                    if run <= 0:
                        print("\n\n\nYou dont have run!")
                    if run > 0:
                        blanks_short()
                        print("You run away from king\n")
                        print("You couldnt get gold\n")
                        day += 1
                        run -= 1
                        choice = input(
                            "Return to main menu? (continue(g) / shop / menu): "
                        ).strip().lower()
                        if choice == "menu":
                            blanks_long()
                            menu()
                        if choice == "g":
                            choice = "start"
                        break
                if choice9 == "yes":
                    break
                if king_hp == 0 or hp == 0:
                    if king_hp == 0:
                        temp_gold = random.randint(15, 30)
                        print(f"You get {temp_gold} gold")
                        gold += temp_gold
                        print(f"\n*Total gold {gold}")
                        day += 1
                        choice = input(
                            "Return to main menu? (continue(g) / shop / menu): "
                        ).strip().lower()
                        if choice == "menu":
                            blanks_long()
                            menu()
                        if choice == "g":
                            choice = "start"
                        break
                    if hp == 0:
                        live -= 1
                        day += 1
                        if live > 0:
                            print("You are dead")
                            choice = input(
                                "Return to main menu? (continue(g) / shop / menu): "
                            ).strip().lower()
                            if choice == "menu":
                                blanks_long()
                                menu()
                            if choice == "g":
                                choice = "start"
                            break
                        elif live == 0:
                            day = 1
                            run = 2
                            live = 4
                            strenght_potion = 0
                            defence_potion = 1
                            health_potion = 0
                            blanks_long()
                            print("You have no live...Game restart")
                            blanks_long()
                            menu()
            goblin_hp = 50
            goblin_attack = 5
            soul_hp = 70
            soul_attack = 8
            king_hp = 100
            king_attack = 10
            hp = 100
            ur_strength = 5
            ur_defence = 5



















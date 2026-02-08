import random
import art

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def pick_card(who):
    card = random.choice(cards)
    if card == 11:
        if sum(who) + card <= 21:
            return 11
        else:
            return 1
    return card

def check_not_ace(who):
    if 11 in who:
        who.remove(11)
        who.append(1)
        return False
    else:
        return True

def check_blackjack(pc1, user1):
    if sum(pc1) == 21:
        print(f"pc got blackjack with cards {pc1}. PC wins ")
        return True
    elif sum(user1) == 21:
        print(f"User got blackjack with cards {user1}. User wins ")
        return True
    elif sum(user1) > 21:
        if not check_not_ace(user1):
            return False
        else:
            print(f"User got cards: {user1}, Total {sum(user1)} This is a bust")
            print("Pc Win")
            return True
    elif sum(pc1) > 21:
        if not check_not_ace(pc1):
            return False
        else:
            print(f"PC got cards: {pc1}, Total {sum(pc1)} This is a bust")
            print("You win")
            return True
    else:
        return False

should_play = input("Do you wish to play blackjack? y or n: ")

while should_play == 'y':
    print(art.logo)
    user = []
    pc = []
    user.append(pick_card(user))
    user.append(pick_card(user))

    pc.append(pick_card(pc))
    pc.append(pick_card(pc))
    print(f"Pc got cards {pc[0]}.")

    should_break = check_blackjack(pc, user)
    user_check = False
    while not should_break and not user_check:
        print(f"User got cards {user}. Total {sum(user)}")
        cho = input("Do you want to pick another?: y or n: ")
        if cho == 'y':
            user.append(pick_card(user))
            should_break = check_blackjack(pc, user)
        else:
            user_check = True

    pc_check = False
    while user_check and not pc_check and not should_break:
        if sum(pc) < 17:
            pc.append(pick_card(pc))
            should_break = check_blackjack(pc, user)
        else:
            if sum(user) > sum(pc):
                print(f"User has scored higher with cards {user}. Total {sum(user)}")
                print(f"Pc cards {pc}, Total {sum(pc)}")
                print("You Win")
                pc_check = True
            elif sum(pc) > sum(user):
                print(f"Pc has scored higher with cards {pc}, Total {sum(pc)}")
                print(f"User cards {user}. Total {sum(user)}")
                print("PC Win")
                pc_check = True
            elif sum(pc) == sum(user):
                print(f"User cards {user}. Total {sum(user)}")
                print(f"Pc cards {pc}, Total {sum(pc)}")
                print("it's a Draw")
                pc_check = True

    should_play = input("Do you wish to play blackjack? y or n: ")
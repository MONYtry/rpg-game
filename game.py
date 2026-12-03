# rpg only text game
import random
import time

#entitys + bosses dnd monser buch inspo
normal_mobs = [
    {"name": "mini Spider", "hp": " 25", "damage": "2"},
    {"name": "Goblin", "hp": "30", "damage": "3"},
    {"name": "Zombie", "hp": "50", "damage": "5"},
    {"name": "Skeleton", "hp": "75", "damage": "6"},
    {"name": "", "hp": "", "damage": ""},
    {"name": "", "hp": "", "damage": ""},
    {"name": "", "hp": "", "damage": ""},
    {"name": "", "hp": "", "damage": ""},
]

bosses = [
    {"name": "The Lich", "hp": "", "damage": ""},
    {"name": "The Ancient Dragon", "hp": "", "damage": ""},
    {"name": "Nekromancer King", "hp": "", "damage": ""},
]

#wapons and items
swords = [
#wooden swords
{"name": "old wooden sword", "damage": "3"},
{"name": "wooden sword", "damage": "5"},
{"name": "perfect wooden sword", "damage": "8"},
#stone swords
{"name": "stone sword", "damage": "12"},
{"name": "stone sword", "damage": "15"},
{"name": "perfect stone sword", "damage": "18"},
#iron swords
{"name": "iron sword", "damage": "21"},
{"name": "iron sword", "damage": "23"},
{"name": "perfect iron sword", "damage": "26"},
#steel swords
{"name": "steel sword", "damage": "28"},
{"name": "steel sword", "damage": "30"},
{"name": "perfect steel sword", "damage": "32"},
#diamond swords
{"name": "damaged diamond sword", "damage": "35"},
{"name": "diamond sword", "damage": "37"},
{"name": "perfect diamond sword", "damage": "40"},


#legendary swords un used
{"name": "heros sword", "damage": ""},
{"name": "the legendary sword", "damage": ""},
]


magic = [
    {"name": "", "hp": "", "damage": ""},
]


bows = [
    {"name": "", "hp": "", "damage": ""},
]


items = [
{"name": "", "hp": "", "damage": ""},
]
#________________________________________________________________________________________________
#infos game start + story
print("game started")
time.sleep(1.5)
                                                    # start
print("dungen => get out")
time.sleep(3)
#________________________________________________________________________________________________
#________________________________________________________________________________________________
#functions
actions = input("""
[r] Look around
[f] Interact
[e] Open inventory

Choose an action: 
""").lower()

#looking around
if actions == "r":
    print("You are looking for something")
    time.sleep(1.5)
    
    chance = random.randint(1, 100)

    if chance <= 60:
        print("You found nothing.")

    elif chance <= 70:
        print("You found an item!")

    elif chance <= 95:
        print("You found a chest!")

    else:
        print("You found nothing")

#interaction
elif actions == "f":
    print("You try to interact with something.")
    time.sleep(1.5)
    
    chance = random.randint(1, 100)

    if chance <= 60:
        print("You found nothing.")

    elif chance <= 80:
        print("You found an item!")

    elif chance <= 99:
        print("You found a tresur!")


elif actions == "e":
    print("You opened your inventory.")

else:
    print("Invalid input.")
#________________________________________________________________________________________________
#________________________________________________________________________________________________
#combat_actions = input("""
#
#attack
#flee
#block
#inventory
#   ^^use item

#""" )

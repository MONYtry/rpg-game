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
    {"name": "Nekromancer King", "hp": "", "damage": ""},
    {"name": "The Ancient Dragon", "hp": "", "damage": ""},
]

#wapons and items
swords = [
#wooden swords
{"name": "old wooden sword", "damage": "3"},
{"name": "wooden sword", "damage": "5"},
{"name": "perfect wooden sword", "damage": "8"},
#stone swords
{"name": "old stone sword", "damage": "12"},
{"name": "stone sword", "damage": "15"},
{"name": "perfect stone sword", "damage": "18"},
#iron swords
{"name": "rusty iron sword", "damage": "21"},
{"name": "iron sword", "damage": "23"},
{"name": "perfect iron sword", "damage": "26"},
#steel swords
{"name": "damaged steel sword", "damage": "28"},
{"name": "steel sword", "damage": "30"},
{"name": "perfect steel sword", "damage": "32"},
#diamond swords
{"name": "damaged damaged diamond sword", "damage": "35"},
{"name": "diamond sword", "damage": "37"},
{"name": "perfect diamond sword", "damage": "40"},

#legendary swords 
{"name": "heros sword", "damage": "50"},
{"name": "the legendary sword", "damage": "100"},
]


magic = [
    {"name": "", "damage": ""},
]


bows = [
    {"name": "", "damage": ""},
]


items = [
    {"name": "small heal potion", "buffs": "heals 10"},
    {"name": "normal heal potion", "buffs": "heals 25"},
    {"name": "large heal potion", "buffs": "heals 50"},
    {"name": "giant heal potion", "buffs": "heals 100"},
    {"name": "universal heal potion", "buffs": "heals everything"},
    {"name": "weak strength potion", "buffs": "gain +5 damage"},
    {"name": "normal strenght potion", "buffs": "gain + 10 damage"},
    {"name": "strong streght potion", "buffs": "gain +20 damage"},
]
#________________________________________________________________________________________________
#------------------------------------------------------------------------------------------------        start game + story
print("game started")
time.sleep(1.5)

print("dungen => get out")
time.sleep(0)
#________________________________________________________________________________________________
#________________________________________________________________________________________________
#functions
while True:
    actions = input("""
    [r] Look around
    [f] Interact
    [e] Open inventory
    [x] skip

    Choose an action: 
    """).lower()

#------------------------------------------------------------------------------------------------        looking around
    if actions == "r":
        print("You are looking for something in the room")
        time.sleep(1.5)
    
        chance = random.randint(1, 100)

    if chance <= 70:
        print("You found nothing.")
        break

    elif chance <= 95:
        print("You found an item!")
        found_sword = random.choice(items)

        print(found_sword["name"])
        print(found_sword["buffs"])
        
        break
    
    else:
        print("You found a chest!")
        break
        
#------------------------------------------------------------------------------------------------        interaction
    elif actions == "f":
        print("You try to interact with something.")
        time.sleep(1.5)
    
        chance = random.randint(1, 100)

        if chance <= 80:
            print("You found nothing.")
            break

        elif chance <= 99:
            print("You found an item!")
            break

        else:
            print("You found a tresur!")
            break
            

#------------------------------------------------------------------------------------------------        inventory
    elif actions == "e":
        print("You opened your inventory.")
        break
#------------------------------------------------------------------------------------------------        skip
    elif actions == "g":
        print("You skiped those options")
        break
#------------------------------------------------------------------------------------------------        invalid input
    else:
        print("Invalid input. Try again")
#________________________________________________________________________________________________


found_sword = random.choice(swords)

print(found_sword["name"])
print(found_sword["damage"], "damage")


#________________________________________________________________________________________________
#------------------------------------------------------------------------------------------------        combat actions
#combat_actions = input("""
#
#attack
#flee
#block
#inventory
#   ^^use item

#""" )

#------------------------------------------------------------------------------------------------        copy paste for later


"""
found_sword = random.choice(swords)

print(found_sword["name"])
print(found_sword["damage"], "damage")


"""

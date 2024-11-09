import time, random
# Hello, Introduction to Programming Students! Welcome to PA2!
# Your task is to implement the necessary functions in this file.

# In this assignment, we will work with dictionaries. Dictionaries are a
# data structure used to store data in key-value pairs.
# For more information, visit:
# https://docs.python.org/3/tutorial/datastructures.html#dictionaries

# DICTIONARIES ------------------------------------------------+
# The main dictionaries you will be working with are `rooms`,
# `room_descriptions`, and `room_objects`:
#   - `rooms`: Contains the room name as the key, and the value is
#     another dictionary where the key is a direction (e.g., 'n' for north)
#     and the value is the adjacent room.
#     Example: rooms['Library'] -> {'n': 'Grand Hall'}
#   - `room_descriptions`: Contains the room name as the key and a
#     description of the room as the value.
#   - `room_objects`: Contains the room name as the key, and the value is
#     a dictionary. One key is `item`, which stores the name of the item
#     in the room, and another key is `in_inventory`, a boolean indicating
#     whether the item has been picked up.

rooms = {
    'Grand Hall': {'n': "Attic", 's': 'Library', 'e': 'Dining Room', 'w': None},
    'Library': {'n': 'Grand Hall', 's': None, 'e': None, 'w': None},
    'Dining Room': {'n': "Kitchen", 's': "Chilly Room", 'e': 'Garden', 'w': 'Grand Hall'},
    'Garden': {'n': None, 's': None, 'e': None, 'w': 'Dining Room'},
    'Secret Room': {'n': None, 's': None, 'e': None, 'w': 'Garden'},
    "Attic": {"n": "Pocket dimension", "s": "Grand Hall", "e": None, "w": None},
    "Pocket dimension": {"n": None, "s": "Attic", "e": None, "w": None},
    "Chilly Room": {"n": "Dining Room", "s": None, "e": None, "w": None},
    "Cellar": {"n": None, "s": None, "e": None, "w": "Kitchen"},
    "Kitchen" : {"n": None, "s": "Dining Room", "e": "Cellar", "w": None},

    # TODO TASK 4 EXPAND THE HOUSE
}

room_descriptions = {
    'Grand Hall': "You stand in the majestic Grand Hall.",
    'Library': "You are surrounded by towering ancient books in the Library.",
    'Dining Room': "The dusty Dining Room feels eerily quiet.",
    'Garden': "You find yourself in an overgrown Garden.",
    'Secret Room': "A mysterious Secret Room with a glowing artifact lies ahead.",
    "Attic": "The Attic feels strange.",
    "Pocket dimension": "You have been rifted into a pocket dimension.",
    "Chilly Room": "Its awfully chilly in this room.",
    "Cellar": "You stepped into the Cellar, no ones been here in a long time",
    "Kitchen" : "You arrived at the Kitchen"

}

room_objects = {
    'Library': {'item': 'ancient_book of secrets', 'in_inventory': False},
    'Dining Room': {'item': 'mysterious hidden key', 'in_inventory': False},
    'Secret Room': {'item': 'glowing artifact', 'in_inventory': False},
    "Pocket dimension": {"item": "THE MACGUFFIN", "in_inventory": False},
    "Attic": {"item": "Dusty Shawl", "in_inventory": False},
    "Cellar": {"item": "Bubbling Drink", "in_inventory": False},


    # TODO TASK 6 MYSTICAL ARTIFACTS
}


# TASK 1 COMMANDS FUNCTIONS -----------------------------------------------------+
# Your first task is to implement the functions for each command.
# Commands represent the input from the player.

# TODO: Implement `Move`. This function updates the player's current room
#       when a valid movement command ('n', 's', 'e', 'w') is given.
#       If the move is valid, update the `current_room` and print the
#       room's description (use `room_descriptions`). If invalid,
#       print "You can't go that way."
def Move(current_room, command):
    if rooms[current_room][command] is None:
        print("You can't go that way! Try another direction.")
    else:
        current_room = rooms[current_room][command]
        print(room_descriptions[current_room])
    return current_room


# TODO: Implement `OpenFrontDoor`. This function checks if the player
#       wins the game. If the player is in the 'Grand Hall' and has 5 items
#       in the inventory, print a victory message and call `exit()`.
def OpenFrontDoor(inventory, current_room):
    if len(inventory) >= 5 and current_room == 'Grand Hall':
        print("The magic door has unlocked. You are free!! \nFor now...")
        exit(0)
    else:
        print("The door is locked. Something must be missing")

# TODO: Implement `OpenSecretRoom`. This function opens the secret room
#       if the player is in the Garden and possesses the "mysterious hidden key".
def OpenSecretRoom(current_room, inventory):
    if current_room == 'Garden':
        if "mysterious hidden key" in inventory:
            rooms[current_room]['e'] = "Secret Room"
            print("You opened the Secret Room")
        elif "mysterious hidden key" not in inventory:
            print("You need the mysterious hidden key to open the secret room")


# TODO: Implement `Get`. This function allows the player to pick up an item
#       in the current room, if it hasn't been picked up yet. Add the item
#       to the player's inventory and mark it as collected.
def Get(current_room, inventory):
    if room_objects[current_room]["item"] in inventory:
        print(f"You have already acquired {room_objects[current_room]['item']}")
    else:
        inventory.append(room_objects[current_room]["item"])
        room_objects[current_room]["in_inventory"] = True
        print(f"You have acquired {room_objects[current_room]['item']}")


# TODO: Implement `ShowInventory`. This function displays all items in the
#       player's inventory.
def ShowInventory(inventory):
    if len(inventory) == 0:
        print("You have no items in your inventory")
    else:
        str_inventory = ""
        i = 0
        for item in inventory:
            str_inventory += item
            if i < len(inventory) - 1:
                str_inventory += ", "
            i += 1
        print(f"Your inventory: {str_inventory}")



# TODO: Implement `Read`. This function allows the player to read the
#       "ancient_book of secrets" if it's in the inventory.
def Read(inventory):
    for item in inventory:
        if item == "ancient_book of secrets":
            print("Try using a mysterious hidden key to find a secret room\n"
                  "The garden looks a little suspicious")
            time.sleep(1)
            print("Real eyes, Realize, Real lies...")
    if "ancient_book of secrets" not in inventory:
        print("How can you read if you don't have a book?")



# TODO: Implement `ToggleHide`. This function toggles the player's hiding
#       state, printing the appropriate message.
def ToggleHide(hiding):
    hiding = not hiding
    if hiding:
        print("You are now hidden")
    else:
        print("You are now unhidden")
    return hiding


# Available Commands -------------------------------------------+
# This function displays all possible player commands.
def Manual():
    print(
        "Available Commands:\n"
        "n = move north\n"
        "s = move south\n"
        "e = move east\n"
        "w = move west\n"
        "o = open an object (e.g. door)\n"
        "g = get an item in the room\n"
        "i = display inventory\n"
        "r = read an item (e.g., book)\n"
        "h = hide/unhide\n"
        "m = show commands\n"
        "q = quit the game\n"
    )


# Exit the game ------------------------------------------------+
def Quit():
    print("Thanks for playing!")
    exit()

# TASK 2 PROCESS COMMAND -----------------------------------------------------+
# TODO: Complete the `ProcessCommand` function. It should check
#       the player's command and call the respective function.
def ProcessCommand(command, current_room, inventory, hiding):
    if command == 'm':
        Manual()
    elif command == 'q':
        Quit()
    elif command in "nsweigro" and hiding:
        print("You need to unhide first!")
    elif command in "nswe" and not hiding:
        current_room = Move(current_room, command)
    elif current_room == 'Garden' and command == 'o' and not hiding:
        OpenSecretRoom(current_room, inventory)
    elif command == 'i' and not hiding:
        ShowInventory(inventory)
    elif command == 'h':
        hiding = ToggleHide(hiding)
    elif command == 'o':
        OpenFrontDoor(inventory, current_room)
    elif command == "g":
        if current_room == 'Library' or current_room == 'Dining Room' or current_room == 'Secret Room' or current_room == 'Pocket dimension' or current_room == "Attic" or current_room == "Cellar":
            Get(current_room, inventory)
        else:
            print("There seems to be nothing here")
    elif command == "r":
        Read(inventory)
    else:
        print("Invalid command.")

    return current_room, hiding

# TASK 3 GHOST INTERACTIONS -------------------------------------------+
# TODO: Implement `GhostEncounterDinningRoom`. This function presents
#       the player with a riddle and checks if they solve it correctly.
def GhostEncounterDinningRoom():
    print("You found a ghost in the Dining Room\n"
          "(DON'T press anything he is going to tell you something)")
    time.sleep(2)
    print("*The ghost wakes up with a yawn*")
    time.sleep(2)
    print("Ghost: Oh hello living creature I haven't seen someone like you in centuries.")
    time.sleep(2)
    print("Ghost: But, I'm glad you are here let's play a game of trivia.")
    time.sleep(2)
    answer = ""
    while answer != "yes" and answer != "no":
        answer = input("Ghost: Wanna play? (yes/no) ")
    if answer == "no":
        time.sleep(1)
        print("You have been killed! The ghost got mad because you didn't play with him.")
        exit()
    time.sleep(1)
    print("Ghost: Okay! Here goes the first question.\n"
          "1st question: What is the capital of Puerto Rico?")
    answer_1 = input()
    if answer_1.lower() != "san juan":
        time.sleep(1)
        print("You have been killed! The answer was wrong.")
        exit()
    time.sleep(1)
    print("Ghost: Correct!\n"
          "2nd question: Who won the elections in PR?")
    answer_2 = input()
    if answer_2.lower() != "jenniffer gonzalez":
        time.sleep(1)
        print("You have been killed! The answer was wrong.")
        exit()
    print("Ghost: Correct!\n"
          "3rd question: Who is the singer of the song 'Un Verano Sin Ti'?")
    answer_3 = input()
    if answer_3.lower() != "bad bunny":
        time.sleep(1)
        print("You have been killed! The answer was wrong.")
        exit()
    time.sleep(1)
    print("Ghost: Correct!\n"
          "Ghost:I'll let you continue your journey")
    time.sleep(2)
    print("*The ghost disappears*")

# TASK 5 MORE GHOSTS -------------------------------------------+
# TODO: Implement `GhostEncounterLibraryRoom`. This function tells
#       the player to hide. If they fail to hide, they lose the game.
def GhostEncounterLibraryRoom():
    print("You found a ghost in the Library room\n"
          "You need to hide because it is going to kill you!")
    check = False
    unhide = False
    while not unhide:
        answer = input('> ')
        if answer == "h" and not check:
            print("You are now hidden")
            time.sleep(2)
            print("Ghost: Ah?? I thought I saw a living creature to take his soul")
            time.sleep(2)
            print("*The ghost proceeds to disappear*")
            check = True
        elif answer == "h" and check:
            print("You are now unhidden")
            unhide = True
        elif answer in "nsweiogr" and not check:
            print("You have been killed!\n"
                  "Did you really think you could outrun a ghost?")
            exit()
        elif answer in "nsweiogr" and check:
            print("You need to unhide first")
    return True

# TODO: Implement `GhostEncounterGardenRoom`. This function makes
#       the player lose an item from their inventory. Remember to update
#       the `room_objects` `in_inventory` to false
def GhostEncounterGardenRoom(inventory):
    time.sleep(1)
    print("You found a ghost in the Garden")
    time.sleep(2)
    print("The ghost scared you and took an item of your inventory and returned it to the place it belongs.")
    if len(inventory) == 0:
        time.sleep(2)
        print("Ghost: LOL! You don't have any items with you.")
        time.sleep(1)
        print("*The ghost disappeared laughing at you*")
        return True
    if len(inventory) == 1:
        lost = inventory.pop()
        time.sleep(2)
        print(f"The ghost took this: {lost}")
        time.sleep(1)
        print("*The ghost disappeared laughing at you*")
        return True
    if len(inventory) >= 2:
        random_v = random.randint(0, len(inventory) - 1)
        lost = inventory.pop(random_v)
        time.sleep(2)
        print(f"The ghost took this: {lost}")
        time.sleep(1)
        print("*The ghost disappeared laughing at you*")
    return True


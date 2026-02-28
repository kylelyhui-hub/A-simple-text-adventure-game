# variables to hold state of entire game:
player_position=0  # This says what room number the player is currently in
got_key=False      # This is true when the player has picked the key up and false otherwise.
key_location=2     # This is the room the key is in (if it has not been picked up)


def get_location_description(location_number):
    descriptions = [
        "You are in the entrance hall of a mansion.\nTo continue through the mansion head east (E).",
        "You are in the main corridor. It stretches out before you.\nYou can go East or West (E or W).",
        "You are standing in a huge dining area.\nYou can go East or West (E or W).",
        "You are plain-looking room. There is a secret door at the back,\nbut you need a key to open it.\nYou can go East or West (E or W).",
        "You are in a magnificent throne room, at the far end of the house.\nYou can only head west (W) from here."
    ]
    return descriptions[location_number]

# main game loop. Continues forever until a break statement is reached:
while True:
    print("DEBUG MESSAGE: ","player_position=",player_position,". got_key=",got_key,
          ". key_location=",key_location if not got_key else "n/a", sep="")
    print(get_location_description(player_position))

    # If key is in this room and player does not have it
    if not got_key and key_location == player_position:
        print("There is a golden key on the floor.")

    user_command = input("What do you want to do next?").lower()

    if user_command == "quit":
        break

    elif user_command == "e":
        if player_position < 4:
            player_position += 1
        else:
            print("Your way is blocked.")

    elif user_command == "w":
        if player_position > 0:
            player_position -= 1
        else:
            print("Your way is blocked.")

    elif user_command == "get key":
        if got_key:
            print("You already have the key.")
        elif key_location == player_position:
            got_key = True
            print("You now have the key.")
        else:
            print("There is no key here.")

    elif user_command == "drop key":
        if not got_key:
            print("You do not have the key.")
        else:
            got_key = False
            key_location = player_position
            print("You have dropped the key.")

    elif user_command == "open door":
        if player_position != 3:
            print("There is no door here.")
        elif not got_key:
            print("You do not have the key.")
        else:
            print("Congratulations, you have won!")
            break

    else:
        print("I don't understand that command.")

    print()  # blank line between turns

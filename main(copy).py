#MC simulator with features such as: whitelist, ban and pardon commands.

import keyboard
import time
import msvcrt


exit_game = False


def clear_input():
    while msvcrt.kbhit():
        msvcrt.getch()


def check_banned(username):
    with open("C:\\Users\\avnik\\Documents\\Python\\Projects\\MC_simulator\\banned_players.txt", "r") as b:
        for player in b.readlines():
            player_name = player.split(",")[0].lower().strip()

            if player_name == username:
                reason = player.split(",")[1].lower().replace("\n", "").strip()
                print(f"Sorry! You are banned from this server! Reason: {reason}")
                break


def check_whitelist(username):
    with open("C:\\Users\\avnik\\Documents\\Python\\Projects\\MC_simulator\\whitelist.txt", "r") as w:
        for player in w.readlines():
            player = player.lower().replace("\n", "")
            if player == username:
                play(username)
                break
        else:
            print(f"You are not whitelisted on this server!")


def start():
    global exit_game
    print("Welcome to Minecraft Java Edition!\n")

    while not exit_game:
        username = input("Please enter your username or press (Q) to quit: ").replace(" ", "").lower()

        if username == 'q':
            print("Goodbye!")
            break  # Exit the loop and end the program

        if check_banned(username):
            return
        if not check_whitelist(username):
            return
        play(username)


def play(username):
    global exit_game
    print("Loading game...Press enter to continue or (Q) to go back to main menu.")
    op = input().lower()
    if op=='q':
        exit_game = True
        start()

    for i in range(5, 0, -1):
        print(f"Loading game in {i} seconds...")
        time.sleep(1)

    key_actions = {
        'w': "Moving forward...",
        'a': "Moving left...",
        's': "Moving backwards...",
        'd': "Moving right...",
        'space': "JUMP!",
        'q': "Exiting game..."
    }

    print("Press w, a, s, d to move, space to jump or q to quit")

    while True:
        time.sleep(0.1)
        for key in key_actions:
            if keyboard.is_pressed(key):
                print(key_actions[key])
                if key == 'q':
                    clear_input()
                    start()
            

if __name__ == '__main__':
    start()

import pynput
from pynput.keyboard import Key, Listener
import threading
import time
import keyboard
import msvcrt


class Game:
    # Global variables to control game state and actions
    key_actions = {
        'w': "Moving forward...",
        'a': "Moving left...",
        's': "Moving backwards...",
        'd': "Moving right...",
        'key.space': "JUMP!",
        'q': "Exiting game..."
    }


    def __init__(self):
        self.exit_game = False
        self.listener_thread = None
        self.keys_pressed = set()
        self.username = ""


    @staticmethod
    def clear_input():
        while msvcrt.kbhit():
            msvcrt.getch()


    def on_press(self, key):
        global exit_game
        try:
            key_str = str(key).lower().replace("'", "")  # Clean the string to match actions
            if key_str in self.__class__.key_actions and key_str not in self.keys_pressed:
                print(self.__class__.key_actions[key_str])
                self.keys_pressed.add(key_str)  # Mark the key as pressed
            if keyboard.is_pressed('q'):  # If 'q' is pressed, exit the game
                exit_game = True
        except AttributeError:
            pass


    # Stop listener when escape key is pressed
    def on_release(self, key):
        key_str = str(key).lower().replace("'", "")  # Clean the string to match actions
        if key_str in self.__class__.key_actions:
            self.__class__.keys_pressed.discard(key_str)  # Remove key from pressed set when released
        if key == Key.esc:
            return False  # Stop listener if escape is pressed


# Function to listen for key events in a separate thread
    def start_listener(self):
        with Listener(on_press=self.on_press, on_release=self.on_release) as listener:
            listener.join()


    def is_banned(self, username):
        with open("C:\\Users\\avnik\\OneDrive\\Documents\\python\\Projects\\MC_simulator\\banned_players.txt", "r") as b:
            for player in b.readlines():
                player_name = player.split(",")[0].lower().strip()

                if player_name == username:
                    reason = player.split(",")[1].lower().replace("\n", "").strip()
                    print(f"Sorry! You are banned from this server! Reason: {reason}")
                    return True
            

    def is_whitelisted(self, username):
        with open("C:\\Users\\avnik\\OneDrive\\Documents\\python\\Projects\\MC_simulator\\whitelist.txt", "r") as w:
            for player in w.readlines():
                player = player.lower().replace("\n", "")
                if player == username:
                    return True

            print(f"You are not whitelisted on this server!")
            return False


    # Main game loop to handle username and game flow
    def start(self):
        print("Welcome to Minecraft Java Edition!\n")

        while not self.exit_game:
            username = input("Please enter your username or press (Q) to quit: ").replace(" ", "").lower()

            if username == 'q':
                print("Goodbye!")
                break  # Exit the loop and end the program

            if not self.is_banned(username) and self.is_whitelisted(username):
                self.username = username
                self.play()


    # Function to run the game after the user is allowed to play
    def play(self):
        global exit_game
        print(f"Loading game for {self.username}... Press Enter to continue or (Q) to go back to the main menu.")

        # Wait for Enter or Quit key before starting countdown
        op = input().lower()
        if op == 'q':
            exit_game = True
            self.start()  # Return to the main menu

        # Start the listener in a separate thread
        listener_thread = threading.Thread(target=self.start_listener)
        listener_thread.daemon = True  # Daemon thread allows it to exit when the main program exits
        listener_thread.start()

        # Game countdown to simulate loading
        for i in range(5, 0, -1):
            print(f"Loading game in {i} seconds...")
            time.sleep(1)

        # Allow user to press keys while in the game loop
        print("Press w, a, s, d to move, space to jump or q to quit")

        # Game loop
        while not exit_game:
            time.sleep(0.1)  # Small delay to avoid high CPU usage during the loop

        Game.clear_input()


# Start the game when the script is executed
if __name__ == '__main__':
    game = Game()
    game.start()

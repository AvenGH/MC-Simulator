from pynput.keyboard import Key, Listener
import threading
import time
import keyboard
import msvcrt
from api_classes.whitelist_api import WhitelistAPI
from api_classes.ban_api import BanAPI
from api_classes.player_api import PlayerAPI

PlayerAPI.connect_db()
WhitelistAPI.connect_db()
BanAPI.connect_db()


class Game:
    # Global variables to control game state and actions
    key_actions = {
        'w': "Moving forward...",
        'a': "Moving left...",
        's': "Moving backwards...",
        'd': "Moving right...",
        'key.space': "JUMP!",
    }


    def __init__(self):
        self.exit_game = False
        self.listener = None
        self.keys_pressed = set()
        self.username = ""


    @staticmethod
    def clear_input():
        while msvcrt.kbhit():
            msvcrt.getch()


    def on_press(self, key):
        try:
            key_str = str(key).lower().replace("'", "")  # Clean the string to match actions
            if key_str in Game.key_actions:
                print(Game.key_actions[key_str])  # Mark the key as pressed

            if key == Key.esc:  # If 'q' is pressed, exit the game
                print("Exiting game...")
                self.exit_game = True

        except AttributeError:
            pass


    # Stop listener when escape key is pressed
    def on_release(self, key):
        key_str = str(key).lower().replace("'", "")  # Clean the string to match actions
        if key_str in Game.key_actions:
            self.keys_pressed.discard(key_str)  # Remove key from pressed set when released
        if key == Key.esc:
            return False  # Stop listener if escape is pressed


# Function to listen for key events in a separate thread
    def start_listener(self):
        with Listener(on_press=self.on_press, on_release=self.on_release) as listener:
            listener.join()


    def is_banned(self, username):
        ban_records = BanAPI.get_banned_players()
        player_ids = [record["player_id"] for record in ban_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username in usernames:
            reason = PlayerAPI.fetch_player_by_username(username)["reason"]
            print(f"Sorry! You are banned from this server! Reason: {reason}")
            return True
            

    def is_whitelisted(self, username):
        whitelist_records = WhitelistAPI.get_whitelisted_players()
        player_ids = [record["player_id"] for record in whitelist_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if not username in usernames:
            print(f"You are not whitelisted on this server!")
            return False
        return True


    # Main game loop to handle username and game flow
    def start(self):
        print("\nWelcome to Minecraft Java Edition!\n")

        username = input("Please enter your username or press (Q) to quit: ")

        if username == 'q':
            print("Goodbye!")
            exit()  # Exit the loop and end the program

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
            self.exit_game = True
            self.start()  # Return to the main menu

        # Game countdown to simulate loading
        for i in range(5, 0, -1):
            print(f"Loading game in {i} seconds...")
            time.sleep(1)

        # Start the listener in a separate thread
        self.listener_thread = threading.Thread(target=self.start_listener)
        self.listener_thread.daemon = True  # Daemon thread allows it to exit when the main program exits
        self.listener_thread.start()

        # Allow user to press keys while in the game loop
        print("Press w, a, s, d to move, space to jump or ESC to quit")

        # Game loop
        while not self.exit_game:
            time.sleep(0.1)  # Small delay to avoid high CPU usage during the loop
            pass

        Game.clear_input()
        self.start()


# Start the game when the script is executed
if __name__ == '__main__':
    game = Game()
    game.start()

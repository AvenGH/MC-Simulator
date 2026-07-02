#ADMIN CONSOLE for performing player commands.
import os

BASE_PATH = "C:\\Users\\avnik\\OneDrive\\Documents\\python\\Projects\\MC_simulator"
WHITELIST_FILE = os.path.join(BASE_PATH, "whitelist.txt")
BANNED_FILE = os.path.join(BASE_PATH, "banned_players.txt")


class AdminConsole:

    @staticmethod
    def load_players(file_path):
        with open(file_path, "r") as f:
            return [player.strip().split(",")[0] for player in f.readlines()]
        

    @staticmethod
    def save_players(file_path, players):
        with open(file_path, "w") as f:
            for player in players:
                f.write(f"{player}\n")


    @staticmethod
    def whitelist(username):
        username = username.replace(" ","")
        players = AdminConsole.load_players(WHITELIST_FILE)
        if username in players:
            print(f"{username} is already on the whitelist!")
            return

        players.append(username)
        AdminConsole.save_players(WHITELIST_FILE, players)
        print(f"{username} has been added to the whitelist!")


    @staticmethod
    def unwhitelist(username):
        username = username.replace(" ","")
        players = AdminConsole.load_players(WHITELIST_FILE)
        if username not in players:
            print(f"{username} is not on the whitelist!")
            return
        
        players.remove(username)
        AdminConsole.save_players(WHITELIST_FILE, players)
        print(f"{username} has been removed from the whitelist!")
            

    @classmethod
    def ban(cls, username):
        username = username.replace(" ","")
        players = [line.split(",")[0] for line in AdminConsole.load_players(BANNED_FILE)]
        if username in players:
            print(f"{username} is already banned!")
            return

        reason = input("Give a reason? ")
        with open(BANNED_FILE, "a") as f:
            f.write(f"{username}, {reason}\n")
        print(f"{username} has been banned for: {reason}.")
        cls.unwhitelist(username)


    @staticmethod
    def pardon(username):
        username = username.replace(" ","")
        players = AdminConsole.load_players(BANNED_FILE)
        if username not in players:
            print(f"{username} is not currently banned!")
            return
        
        players.remove(username)
        AdminConsole.save_players(BANNED_FILE, players)
        print(f"{username} has been unbanned!")        

    
    @classmethod
    def main(cls):
        print("Administrator Console:\n")

        commands = {
            'whitelist': cls.whitelist,
            'unwhitelist': cls.unwhitelist,
            'ban': cls.ban,
            'pardon': cls.pardon,
        }

        while True:
            print("Commands: whitelist, unwhitelist, ban, pardon, exit")
            cmd = input("Enter command: ").lower()

            if cmd in commands:
                username = input("Enter username: ").lower().strip()
                commands[cmd](username)
            elif cmd=='exit':
                print("Exiting Admin Console.")
                break
            else:
                print(f"Unknown command '{cmd}'. Try again.")


if __name__ == "__main__":
    AdminConsole.main()


    



    

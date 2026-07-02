#ADMIN CONSOLE for performing player commands.
import os
from api_classes.player_api import PlayerAPI
from api_classes.whitelist_api import WhitelistAPI
from api_classes.ban_api import BanAPI
from util import generate_random_id

PlayerAPI.connect_db()
WhitelistAPI.connect_db()
BanAPI.connect_db()


class AdminConsole:

    @staticmethod
    def whitelist(username):
        username = username.replace(" ","")
        whitelist_records = WhitelistAPI.get_whitelisted_players()
        player_ids = [record["player_id"] for record in whitelist_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username in usernames:
            print(f"{username} is already on the whitelist!")
            return
        
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"Player '{username}' does not exist.")
            return
        
        player_id = player["ID"]
        whitelist_id = generate_random_id.generate_whitelist_id()

        WhitelistAPI.whitelist_player(whitelist_id, player_id)
        print(f"{username} has been added to the whitelist!")


    @staticmethod
    def unwhitelist(username):
        username = username.replace(" ","")
        whitelist_records = WhitelistAPI.get_whitelisted_players()
        player_ids = [record["player_id"] for record in whitelist_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username not in usernames:
            print(f"{username} is not on the whitelist!")
            return
        
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"Player '{username}' does not exist.")
            return
        
        player_id = player["ID"]

        WhitelistAPI.unwhitelist_player(player_id)
        print(f"{username} has been removed from the whitelist!")
            

    @classmethod
    def ban(cls, username):
        username = username.replace(" ","")
        ban_records = BanAPI.get_banned_players()
        player_ids = [record["player_id"] for record in ban_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username in usernames:
            print(f"{username} is already banned!")
            return

        reason = input("Give a reason? ")

        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"Player '{username}' does not exist.")
            return
        
        player_id = player["ID"]
        ban_id = generate_random_id.generate_ban_id()

        BanAPI.ban_player(ban_id, player_id, reason)
        print(f"{username} has been banned for: {reason}.")
        cls.unwhitelist(username)


    @staticmethod
    def pardon(username):
        username = username.replace(" ","")
        ban_records = BanAPI.get_banned_players()
        player_ids = [record["player_id"] for record in ban_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username not in usernames:
            print(f"{username} is not currently banned!")
            return
        
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"Player '{username}' does not exist.")
            return
        
        player_id = player["ID"]

        BanAPI.unban_player(player_id)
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
            print("Commands: whitelist, unwhitelist, ban, pardon, exit.")
            print("Enter command and then username.")
            user_input = input("/").lower()
            cmd = user_input.split(" ")[0]
            if user_input.replace(" ","") == cmd:
                print("Please specify username.")
                break
            
            username = user_input.split(" ")[1]

            if cmd not in commands:
                print(f"Unknown command '{cmd}'. Try again.")
                break

            if cmd == 'exit':
                print("Exiting Admin Console.")
                break

            commands[cmd](username)


if __name__ == "__main__":
    AdminConsole.main()


    



    

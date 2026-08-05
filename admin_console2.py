#ADMIN CONSOLE for performing player commands.
import os
from api_classes.player_api import PlayerAPI
from api_classes.whitelist_api import WhitelistAPI
from api_classes.ban_api import BanAPI
from util import generate_random_id
import datacomp as dc
import access_data as ad

PlayerAPI.connect_db()
WhitelistAPI.connect_db()
BanAPI.connect_db()


class AdminConsole:

    @staticmethod
    def whitelist(user_input, cmd):
        if user_input.replace(" ","") == cmd:
            print("\nPlease specify username.")
            return
        
        username = user_input.split(" ")[1]

        username = username.replace(" ","")
        whitelist_records = WhitelistAPI.get_whitelisted_players()
        player_ids = [record["player_id"] for record in whitelist_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username in usernames:
            print(f"\n{username} is already on the whitelist!")
            return
        
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"\nPlayer '{username}' does not exist.")
            return
        
        player_id = player["ID"]
        whitelist_id = generate_random_id.generate_whitelist_id()

        WhitelistAPI.whitelist_player(whitelist_id, player_id)
        print(f"\n{username} has been added to the whitelist!")


    @staticmethod
    def unwhitelist(user_input, cmd):
        if user_input.replace(" ","") == cmd:
            print("\nPlease specify username.")
            return
        
        username = user_input.split(" ")[1]

        username = username.replace(" ","")
        whitelist_records = WhitelistAPI.get_whitelisted_players()
        player_ids = [record["player_id"] for record in whitelist_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username not in usernames:
            print(f"\n{username} is not on the whitelist!")
            return
        
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"\nPlayer '{username}' does not exist.")
            return
        
        player_id = player["ID"]

        WhitelistAPI.unwhitelist_player(player_id)
        print(f"\n{username} has been removed from the whitelist!")
            

    @classmethod
    def ban(cls, user_input, cmd):
        if user_input.replace(" ","") == cmd:
            print("\nPlease specify username.")
            return
        
        username = user_input.split(" ")[1]

        username = username.replace(" ","")
        ban_records = BanAPI.get_banned_players()
        player_ids = [record["player_id"] for record in ban_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username in usernames:
            print(f"\n{username} is already banned!")
            return

        reason = input("Give a reason? ")

        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"\nPlayer '{username}' does not exist.")
            return
        
        player_id = player["ID"]
        ban_id = generate_random_id.generate_ban_id()

        BanAPI.ban_player(ban_id, player_id, reason)
        print(f"\n{username} has been banned for: {reason}.")
        cls.unwhitelist(user_input, cmd)


    @classmethod
    def banlist(cls, user_input, cmd):
        banned_players = BanAPI.get_banned_players()
        if not banned_players:
            print("No players are currently banned.")
            return

        print("\nBanned Players:")
        for player in banned_players:
            print(PlayerAPI.fetch_player_by_id(player["player_id"])["username"])


    @staticmethod
    def pardon(user_input, cmd):
        if user_input.replace(" ","") == cmd:
            print("\nPlease specify username.")
            return
        
        username = user_input.split(" ")[1]

        username = username.replace(" ","")
        ban_records = BanAPI.get_banned_players()
        player_ids = [record["player_id"] for record in ban_records]
        usernames = [PlayerAPI.fetch_player_by_id(player_id)["username"] for player_id in player_ids]
        if username not in usernames:
            print(f"\n{username} is not currently banned!")
            return
        
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"\nPlayer '{username}' does not exist.")
            return
        
        player_id = player["ID"]

        BanAPI.unban_player(player_id)
        print(f"{username} has been unbanned!")


    @staticmethod
    def kick(user_input, cmd):
        if user_input.replace(" ","") == cmd:
            print("\nPlease specify username.")
            return
        
        username = user_input.split(" ")[1]

        username = username.replace(" ","")
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"\nPlayer '{username}' does not exist.")
            return

        PlayerAPI.modify_player(player["ID"], "kicked", True)
        print(f"\n[SERVER] Kicked player {username} from server")


    @staticmethod
    def clear(user_input, cmd):
        if user_input.replace(" ","") == cmd:
            print("\nPlease specify username.")
            return
        
        username = user_input.split(" ")[1]

        username = username.replace(" ","")
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"\nPlayer '{username}' does not exist.")
            return

        PlayerAPI.modify_player(player["ID"], "inventory", [])
        print(f"\n[SERVER] Removed all items from player {username}")


    @staticmethod
    def give(user_input):
        item_qty = 1
        if len(user_input.split()) == 1:
            print("\nPlease specify username.")
            return

        if len(user_input.split()) == 2:
            print("\nPlease specify item name.")
            return

        if len(user_input.split()) == 4:
            item_qty = user_input.split()[3]
            item_qty = item_qty.replace(" ","")

        if len(user_input.split()) > 4:
            
            item_name = user_input.split()[2].replace(" ","")
            item_qty = user_input.split()[3].replace(" ","")
            trailing_data = user_input.split()[4].replace(" ","")
            """
            command_snippet = user_input[:user_input.index(trailing_data) + len(trailing_data)]

            if len(command_snippet) > 30:
                command_snippet = "..." + command_snippet[-20:]
            """
            print(f"\nExpected whitespace to end one argument, but found trailing data at position {user_input.index(trailing_data)}: {user_input}<--[HERE]")
            return

        username = user_input.split()[1]
        item_name = user_input.split()[2]
        username = username.replace(" ","")

        if not dc.is_int(item_qty):
            print(f"\nExpected integer at position {user_input.index(item_qty)}: {user_input}<--[HERE]")
            return

        if not dc.is_positive_int(item_qty):
            print(f"\nInteger must not be less than 1, found {item_qty} at position {user_input.index(item_qty)}: {user_input}<--[HERE]")
            return

        if int(item_qty) > 2147483647:
            print(f"\nInteger must not be more than 2147483647, found {item_qty} at position {user_input.index(item_qty)}: {user_input}<--[HERE]")
            return
        
        player = PlayerAPI.fetch_player_by_username(username)
        if player is None:
            print(f"\nPlayer '{username}' does not exist.")
            return

        item_name = item_name.replace(" ","")

        current_inventory = PlayerAPI.fetch_player_by_username(username)["inventory"]
        current_inventory.append(item_name.title()+" x"+str(item_qty))
        PlayerAPI.modify_player(player["ID"], "inventory", current_inventory)
        print(f"\n[SERVER] Gave {item_qty} [{item_name.title()}] to {username}")


    @classmethod
    def set_difficulty(cls, user_input, cmd):
        server_properties = ad.loadData("text", "server_properties.json")
        current_difficulty = server_properties["gamemode"]
        if len(user_input.split(" ")) == 1:
            print(f"\n[SERVER] The difficulty is {current_difficulty}")
            return
        
        if len(user_input.split(" ")) == 2:
            difficulty = user_input.split(" ")[1].lower()
            if difficulty in ["peaceful", "easy", "normal", "hard"]:
                print(f"[SERVER] The difficulty has been set to {difficulty.title()}")
                server_properties["gamemode"] = difficulty.title()
                ad.saveData("text", "server_properties.json", server_properties)
                return

            print(f"Unknown difficulty '{difficulty.title()}'")

        if len(user_input.split(" ")) > 2:
            trailing_data = user_input.split()[2].replace(" ","")
            print(f"\nExpected whitespace to end one argument, but found trailing data at position {user_input.index(trailing_data)}: {user_input}<--[HERE]")
            return


    @classmethod
    def set_gamemode(cls, user_input, cmd):
        server_properties = ad.loadData("text", "server_properties.json")
        current_gamemode = server_properties["gamemode"]

        if len(user_input.split(" ")) == 1:
            print(f"\n[SERVER] The gamemode is {current_gamemode}")
            return
        
        if len(user_input.split(" ")) == 2:
            gamemode = user_input.split(" ")[1].lower()
            if gamemode in ["creative", "survival", "spectator", "adventure"]:
                print(f"[SERVER] The gamemode has been set to {gamemode.title()}")
                server_properties["gamemode"] = gamemode.title()
                ad.saveData("text", "server_properties.json", server_properties)
                return

            if gamemode == "default":
                print(f"[SERVER] The gamemode has been set to default game mode {server_properties["default-gamemode"].title()}")
                server_properties["gamemode"] = server_properties["default-gamemode"]
                ad.saveData("text", "server_properties.json", server_properties)
                return

            print(f"Unknown gamemode '{gamemode.title()}'")

        if len(user_input.split(" ")) > 2:
            trailing_data = user_input.split()[2].replace(" ","")
            print(f"\nExpected whitespace to end one argument, but found trailing data at position {user_input.index(trailing_data)}: {user_input}<--[HERE]")
            return


    @classmethod
    def main(cls):
        print("Administrator Console:")

        commands = {
            'whitelist': cls.whitelist,
            'unwhitelist': cls.unwhitelist,
            'ban': cls.ban,
            'banlist': cls.banlist,
            'pardon': cls.pardon,
            'kick': cls.kick,
            'clear': cls.clear,
            'give': cls.give,
            'difficulty': cls.set_difficulty,
            'gamemode': cls.set_gamemode,
            'exit': exit
        }

        while True:
            print("\nType command and press enter:\n")
            user_input = input("/").lower()
            cmd = user_input.split(" ")[0]

            if cmd not in commands:
                print(f"Unknown command '{cmd}'. Try again.")
                continue

            if cmd == 'exit':
                print("Exiting Admin Console.")
                continue

            commands[cmd](user_input, cmd)


if __name__ == "__main__":
    AdminConsole.main()


    



    

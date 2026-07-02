import access_data as ad
from api_classes.player_api import PlayerAPI
from api_classes.whitelist_api import WhitelistAPI
from api_classes.ban_api import BanAPI
import random


def generate_player_id():
    existing_player_ids = [player["ID"] for player in PlayerAPI.get_users()]
    new_id = random.randint(1, 9999)
    if new_id in existing_player_ids:
        generate_player_id()
    return new_id

def generate_whitelist_id():
    existing_whitelist_ids = [record["ID"] for record in WhitelistAPI.get_whitelisted_players()]
    new_id = random.randint(1, 9999)
    if new_id in existing_whitelist_ids:
        generate_whitelist_id()
    return new_id

def generate_ban_id():
    existing_ban_ids = [record["ID"] for record in BanAPI.get_banned_players()]
    new_id = random.randint(1, 9999)
    if new_id in existing_ban_ids:
        generate_ban_id()
    return new_id

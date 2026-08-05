from db_manager import DBManager
from datetime import datetime

today = datetime.today()


class WhitelistAPI:
    db = None
    cursor = None

    # Attempts to connect to database and returns error if connection is unsuccessful
    @classmethod
    def connect_db(cls):
        try:
            cls.db = DBManager("MC Simulator")
            cls.cursor = cls.db.get_cursor()
            print("Connected to database successfully.")
        except Exception as e:
            print(f"Error connecting to database: {e}")

    # Fetches all whitelist records from the DB table
    @classmethod
    def get_whitelisted_players(cls):
        cls.cursor.execute("SELECT * FROM whitelist")
        records = cls.cursor.fetchall()
        return records
    
    # Fetches a particular whitelist record given the player id
    @classmethod
    def fetch_whitelisted_player_by_id(cls, player_id):
        cls.cursor.execute(f"SELECT * FROM whitelist WHERE player_id = %s", (player_id, ))
        record = cls.cursor.fetchone()
        return record

    # Adds a whitelisted player to the database
    @classmethod
    def whitelist_player(cls, whitelist_id, player_id):
        cls.cursor.execute(
            """
            INSERT INTO whitelist (
                "ID", player_id, date
            ) VALUES (%s, %s, %s)
            """, (whitelist_id, player_id, today)
        )

        return True
    
    # Removes a whitelisted player from the database
    @classmethod
    def unwhitelist_player(cls, player_id):
        cls.cursor.execute(
            f"DELETE FROM whitelist WHERE player_id = %s", (player_id, )
        )

    # Clears all whitelisted players
    @classmethod
    def clear_whitelist(cls):
        cls.cursor.execute(
            f"DELETE FROM whitelist"
        )
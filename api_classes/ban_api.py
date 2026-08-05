from db_manager import DBManager
from datetime import datetime

today = datetime.today()


class BanAPI:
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

    # Fetches all ban records from the DB table
    @classmethod
    def get_banned_players(cls):
        cls.cursor.execute("SELECT * FROM banned_players")
        records = cls.cursor.fetchall()
        return records
    
    # Fetches a particular ban record given the player id
    @classmethod
    def fetch_banned_player_by_id(cls, player_id):
        cls.cursor.execute(f"SELECT * FROM banned_players WHERE player_id = %s", (player_id, ))
        record = cls.cursor.fetchone()
        return record

    # Adds a banned player to the database
    @classmethod
    def ban_player(cls, ban_id, player_id, reason):
        cls.cursor.execute(
            """
            INSERT INTO banned_players (
                "ID", player_id, date, reason
            ) VALUES (%s, %s, %s, %s)
            """, (ban_id, player_id, today, reason)
        )

        return True
    
    # Removes a baned player from the database
    @classmethod
    def unban_player(cls, player_id):
        cls.cursor.execute(
            f"DELETE FROM banned_players WHERE player_id = %s", (player_id, )
        )

    # Clears all banned players
    @classmethod
    def clear_ban_list(cls):
        cls.cursor.execute(
            f"DELETE FROM banned_players"
        )
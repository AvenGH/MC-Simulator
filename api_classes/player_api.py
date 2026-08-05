from db_manager import DBManager


class PlayerAPI:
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

    # Fetches all players from the DB table
    @classmethod
    def get_users(cls):
        cls.cursor.execute("SELECT * FROM players")
        bookings = cls.cursor.fetchall()
        return bookings
    
    # Fetches a particular player given the id
    @classmethod
    def fetch_player_by_id(cls, user_id):
        cls.cursor.execute(f"SELECT * FROM players WHERE \"ID\" = %s", (user_id, ))
        player = cls.cursor.fetchone()
        return player
    
    # Fetches a particular player given the username
    @classmethod
    def fetch_player_by_username(cls, username):
        cls.cursor.execute(f"SELECT * FROM players WHERE username = %s", (username, ))
        player = cls.cursor.fetchone()
        return player
    
    # Fetches a particular player given the email
    @classmethod
    def fetch_player_by_email(cls, email):
        cls.cursor.execute(f"SELECT * FROM players WHERE email = %s", (email, ))
        player = cls.cursor.fetchone()
        return player

    # Adds a player record to the database
    @classmethod
    def add_player(cls, player_id, username, email, inventory):
        cls.cursor.execute(
            """
            INSERT INTO players (
                "ID", username, email, inventory
            ) VALUES (%s, %s, %s, %s)
            """, (player_id, username, email, inventory)
        )

        return True
    
    # Makes changes to a player record
    @classmethod
    def modify_player(cls, player_id, field, value):
        cls.cursor.execute(
            f"UPDATE players SET {field} = %s WHERE \"ID\" = %s", (value, player_id)
        )
    
    # Deletes the player record from the database
    @classmethod
    def delete_player(cls, player_id):
        cls.cursor.execute(
            f"DELETE FROM players WHERE \"ID\" = %s", player_id
        )

    # Deletes all players from the database
    @classmethod
    def delete_all_players(cls):
        cls.cursor.execute(
            f"DELETE FROM players"
        )


if __name__ == '__main__':
    PlayerAPI.connect_db()
    #PlayerAPI.add_player(5, "username", "avnikumar32@gmail.com", ["Rotten Flesh", "Raw Chicken"])
    print(PlayerAPI.fetch_player_by_id(5)["inventory"])
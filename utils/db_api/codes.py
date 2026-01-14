import sqlite3


def new_codes_tables():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS app (
            apps_kod INTEGER PRIMARY KEY AUTOINCREMENT,
            file_id VARCHAR(50) UNIQUE,       
            caption VARCHAR(70)
        )
        ''')
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS game (
            game_kod INTEGER PRIMARY KEY AUTOINCREMENT,
            file_id VARCHAR(50) UNIQUE,
            caption VARCHAR(70)           
        )
        """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS film (
            film_kod INTEGER PRIMARY KEY AUTOINCREMENT,
            file_id VARCHAR(50) UNIQUE,
            caption VARCHAR(70)           
        )
        """)

    conn.commit()
    conn.close()
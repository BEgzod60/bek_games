import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

def add_app_to_db(file_id, caption):
    cursor.execute(
        "INSERT INTO app (file_id, caption) VALUES (?, ?)",
        (file_id, caption)
    )
    conn.commit()

def add_game_to_db(file_id, caption):
    cursor.execute(
        "INSERT INTO game (file_id, caption) VALUES (?, ?)",
        (file_id, caption)
    )
    conn.commit()

def add_film_to_db(file_id, caption):
    cursor.execute(
        "INSERT INTO film (file_id, caption) VALUES (?, ?)",
        (file_id, caption)
    )
    conn.commit()

def game_exists(file_id: str) -> bool:
    cursor.execute(
        "SELECT 1 FROM game WHERE file_id = ? LIMIT 1",
        (file_id,)
    )
    return cursor.fetchone() is not None

def get_game_code_by_file(file_id):
    cursor.execute(
        "SELECT game_kod FROM game WHERE file_id = ?",
        (file_id,)
    )
    row = cursor.fetchone()
    return row[0] if row else None
# ILOVA UCHUUN
def app_exists(file_id: str) -> bool:
    cursor.execute(
        "SELECT 1 FROM app WHERE file_id = ? LIMIT 1",
        (file_id,)
    )
    return cursor.fetchone() is not None

def get_app_code_by_file(file_id):
    cursor.execute(
        "SELECT apps_kod FROM app WHERE file_id = ?",
        (file_id,)
    )
    row = cursor.fetchone()
    return row[0] if row else None
#KINO UCHUUUUUN

def kino_exists(file_id: str) -> bool:
    cursor.execute(
        "SELECT 1 FROM film WHERE file_id = ? LIMIT 1",
        (file_id,)
    )
    return cursor.fetchone() is not None

def get_kino_code_by_file(file_id):
    cursor.execute(
        "SELECT film_kod FROM film WHERE file_id = ?",
        (file_id,)
    )
    row = cursor.fetchone()
    return row[0] if row else None

def get_last_kino_code():
    cursor.execute("SELECT MAX(film_kod) FROM film")
    result = cursor.fetchone()[0]
    return result if result else 0

def get_last_app_code():
    cursor.execute("SELECT MAX(apps_kod) FROM app")
    result = cursor.fetchone()[0]
    return result if result else 0

def get_last_game_code():
    cursor.execute("SELECT MAX(game_kod) FROM game")
    result = cursor.fetchone()[0]
    return result if result else 0


#Kod tekshirish
def check_app_code(message_code):
    cursor.execute("""
        Select file_id, caption FROM app WHERE apps_kod = ?
    """, (message_code,))
    result = cursor.fetchone()
    return result

def check_game_code(message_code):
    cursor.execute("""
        Select file_id, caption FROM game WHERE game_kod = ? 
    """, (message_code,))
    result = cursor.fetchone()
    return result

def check_film_code(message_code):
    cursor.execute("""
        Select file_id, caption FROM film WHERE film_kod = ? 
    """, (message_code,))
    result = cursor.fetchone()
    return result
import sqlite3

connection = sqlite3.connect("dictionary.db")
cursor = connection.cursor()

cursor.execute(
    """CREATE TABLE IF NOT EXISTS words (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        eng_word TEXT,
        ru_word TEXT
    )"""
)

with open("spotlight_1_9_words_only.txt", "r", encoding="utf-8") as file:
    for line in file:
        eng_word, ru_word = line.strip().split(' — ', maxsplit=1)
        cursor.execute("INSERT INTO words (eng_word, ru_word) VALUES (?, ?)", (eng_word, ru_word))

connection.commit()
connection.close()
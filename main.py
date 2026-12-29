from fastapi import *
import sqlite3
import json

app=FastAPI()

@app.get("/")
def redirect_from_slash():
    return responses.RedirectResponse(status_code=301, url="/home")

@app.get("/home")
def home():
    with sqlite3.connect("dictionary.db") as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT eng_word, ru_word FROM words ORDER BY RANDOM() LIMIT 10")
        return cursor.fetchall()
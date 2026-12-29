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
        resp_eng = []
        resp_ru = []
        resp = str()
        for i in range(10):
            cursor.execute("SELECT eng_word, ru_word FROM words ORDER BY RANDOM() LIMIT 1")
            resp_e, resp_r = cursor.fetchone()
            resp_eng.append(resp_e)
            resp_ru.append(resp_r)
        for i in range(len(resp_eng)):
            resp += f"{resp_eng[i]} - {resp_ru[i]} \n"
        return resp
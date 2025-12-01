from fastapi import FastAPI
from db.init_db import init_db

app = FastAPI()

init_db()

@app.get("/")
def root():
    return {"msg": "OK"}

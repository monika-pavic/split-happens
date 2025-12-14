import uvicorn
from fastapi import FastAPI
from db.init_db import init_db
from db.session import get_db_session

app = FastAPI()

@app.on_event("startup")
def startup() -> None:
    try:
        db = next(get_db_session())
        init_db(db)
    except Exception as e:
        print(f"Failed to initialize database: {e}")
    finally:
        db.close()

@app.get("/")
def root():
    return {"msg": "OK"}


if __name__ == "__main__":

    uvicorn.run(app, host="127.0.0.1", port=8000)

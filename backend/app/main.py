from typing import List
from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from pydantic import BaseModel

engine = create_engine("sqlite:///test.db", echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(250), nullable=False)
    author = Column(String(250), nullable=False)
    year = Column(Integer, nullable=False)
    genre = Column(String(100))

class TestBook(BaseModel):
    id: int
    title: str
    author: str

    class Config:
        orm_mode = True

Base.metadata.create_all(engine)


app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/books", response_model=List[TestBook])
def get_books(db: Session = Depends(get_db)):
    books = db.query(Book).all()
    return books

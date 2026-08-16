from sqlalchemy.orm import Session
from typing import Optional
import models, schemas

def get_books(db: Session, skip: int = 0, limit: int = 10, author: Optional[str] = None, genre: Optional[str] = None):
    query = db.query(models.BookModel)
    if author:
        query = query.filter(models.BookModel.author.ilike(f"%{author}%"))
    if genre:
        query = query.filter(models.BookModel.genre.ilike(f"%{genre}%"))
    return query.offset(skip).limit(limit).all()

def get_book(db: Session, book_id: int):
    return db.query(models.BookModel).filter(models.BookModel.id == book_id).first()

def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.BookModel(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int):
    db_book = db.query(models.BookModel).filter(models.BookModel.id == book_id).first()
    if db_book:
        db.delete(db_book)
        db.commit()
        return True
    return False
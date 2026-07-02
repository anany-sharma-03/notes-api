from fastapi import APIRouter, Depends, HTTPException,Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Note,Category
from app.schemas import CategoryCreate, CategoryResponse, NoteCreate, NoteResponse, NoteUpdate 

router = APIRouter()


@router.post("/notes",response_model=NoteResponse,status_code=201)
def post_note(note:NoteCreate,db:Session = Depends(get_db)):
        category = db.get(Category, note.category_id)
        if category is None:
            raise HTTPException(status_code=404,detail="Category not found")
        note_db = Note(
            title = note.title,
            content = note.content
        )
        note_db.category = category
        db.add(note_db)
        db.commit()
        db.refresh(note_db)
        return note_db


@router.get("/notes", response_model=list[NoteResponse])
def get_notes(
    search: str | None = Query(default=None),
    limit : int = Query(default=20,ge=1,le=100),
    offset : int = Query(default=0,ge=0),
    db: Session = Depends(get_db)):
    query = (select(Note)
             .where(Note.is_archived.is_(False)).
             order_by(Note.created_at.desc()).
             limit(limit)
             .offset(offset)
    )
    if search:
        query = query.where(
            Note.title.ilike(f"%{search}%")
        )
    notes = db.scalars(query).all()
    return notes

@router.get("/notes/{id}",response_model=NoteResponse)
def get_note_by_id(id:int,db:Session = Depends(get_db)):
    note = db.get(Note,id)
    if note is None or note.is_archived:
        raise HTTPException(status_code=404,detail="Note not found")
    return note

@router.put("/notes/{id}",response_model=NoteResponse)
def update_note(id:int,update_detail:NoteUpdate,db:Session = Depends(get_db)):
    note = db.get(Note,id)
    if note is None or note.is_archived:
        raise HTTPException(status_code=404,detail="Note not found")
    note.title = update_detail.title
    note.content = update_detail.content
    db.commit()
    db.refresh(note)
    return note

@router.delete("/notes/{id}")
def delete_note(id:int,db:Session = Depends(get_db)):
    note = db.get(Note,id)
    if note is None or note.is_archived:
        raise HTTPException(status_code=404,detail="Note not found")
    note.is_archived = True
    db.commit()
    return {
        "message" : "Note Archived successfully"
    }

@router.post("/categories",status_code=201)
def create_category(category : CategoryCreate,db:Session = Depends(get_db)):
    category_db = Category(
        name = category.name
    )
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db

@router.get("/categories/{id}",response_model=CategoryResponse)
def get_notes_in_category(id:int ,db : Session = Depends(get_db)):
    category = db.get(Category,id)
    if category is None:
        raise HTTPException(status_code=404,detail="Category not found")
    return category
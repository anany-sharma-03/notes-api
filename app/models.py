from datetime import datetime
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database import Base
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer,String


class Note(Base):
    __tablename__ = "notes"
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    title : Mapped[str] = mapped_column(String(50))
    content : Mapped[str] = mapped_column(String)
    created_at : Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)
    updated_at : Mapped[datetime] = mapped_column(DateTime,onupdate=datetime.utcnow,default=datetime.utcnow)
    is_archived : Mapped[bool] = mapped_column(Boolean,default=False)
    category_id : Mapped[int] = mapped_column(Integer,ForeignKey("categories.id"))
    category : Mapped["Category"] = relationship(back_populates="notes")


class Category(Base):
    __tablename__ = 'categories'
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    name : Mapped[str] = mapped_column(String(50))
    notes : Mapped[list["Note"]]= relationship(back_populates="category")
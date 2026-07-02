from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class NoteCreate(BaseModel):
    title : str = Field(min_length=1,max_length=50)
    content : str 
    category_id : int

class CategoryCreate(BaseModel):
    name: str = Field(min_length=1,max_length=50)


class NoteUpdate(BaseModel):
    title : str = Field(min_length=1,max_length=50)
    content : str


class NoteSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title : str


class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int
    name : str 
    notes : list[NoteSummary]

class NoteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int
    title : str
    content : str
    created_at : datetime
    updated_at : datetime


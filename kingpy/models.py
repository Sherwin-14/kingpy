"""Pydantic models for Stephen King API responses."""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class VillainReference(BaseModel):
    """Villain reference within a book."""
    
    name: str
    url: str

class Book(BaseModel):
    """Stephen King book model."""
    
    id: int
    year: int = Field(alias="Year")
    title: str = Field(alias="Title")
    handle: str
    publisher: Optional[str] = Field(default=None, alias="Publisher")
    isbn: Optional[str] = Field(default=None, alias="ISBN")
    pages: Optional[int] = Field(default=None, alias="Pages")
    notes: List[str] = Field(default_factory=list, alias="Notes")
    created_at: datetime
    villains: List[VillainReference] = Field(default_factory=list)
    
    model_config = {
        "populate_by_name": True, 
    }

class BooksResponse(BaseModel):
    """Response wrapper for GET /api/books endpoint."""
    
    data: List[Book]
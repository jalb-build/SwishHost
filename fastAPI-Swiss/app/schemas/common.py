from pydantic import BaseModel
from typing import List, TypeVar, Generic, Optional
from datetime import datetime

T = TypeVar('T')


class Error(BaseModel):
    error: str
    code: str


class ActionResult(BaseModel):
    success: bool
    message: str


class Pagination(BaseModel):
    page: int
    pageSize: int
    totalPages: int
    totalItems: int


class PaginatedResponse(BaseModel, Generic[T]):
    data: List[T]
    pagination: Pagination

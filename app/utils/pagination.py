"""
Pagination utilities
"""
from typing import Generic, TypeVar, List
from pydantic import BaseModel

T = TypeVar('T')


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response model"""
    items: List[T]
    total: int
    page: int
    page_size: int
    pages: int
    
    class Config:
        json_encoders = {
            # Add any custom encoders if needed
        }


def paginate(items: List[T], page: int, page_size: int, total: int) -> PaginatedResponse[T]:
    """Create a paginated response"""
    pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        pages=pages
    )

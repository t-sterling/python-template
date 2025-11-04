from fastapi import APIRouter
from pydantic import BaseModel
from loguru import logger

router = APIRouter()

class BookRequest(BaseModel):
    title: str

class BookResponse(BaseModel):
    isbn: str
    publisher: str
    author: str
    price: int


@router.post("/", summary="book request")
def findBook(req: BookRequest) -> BookResponse:
    logger.info(f"echo requests: {req.message}")
    return BookResponse(
        isbn="fdsdf",
        publisher="orielly",
        author="bob",
        price=20
    )

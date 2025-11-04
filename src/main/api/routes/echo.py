from fastapi import APIRouter, Depends
from pydantic import BaseModel
from loguru import logger
from ..deps import get_echo_service

router = APIRouter()

class EchoRequest(BaseModel):
    message: str

class EchoResponse(BaseModel):
    reply: str

@router.post("/", summary="echo request")
def echo(req: EchoRequest, svc=Depends(get_echo_service)):
    logger.info(f"echo requests: {req.message}")
    return EchoResponse(reply=req.message)

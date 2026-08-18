from fastapi import APIRouter
from fastapi.responses import FileResponse


router = APIRouter()


@router.get("/chat")
def chat_page():

    return FileResponse(
        "app/templates/ai/chat.html"
    )
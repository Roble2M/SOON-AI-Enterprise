from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.database.session import SessionLocal
from app.models.document import Document

router = APIRouter(tags=["Document Pages"])

templates = Jinja2Templates(directory="app/templates")


@router.get("/documents", response_class=HTMLResponse)
def documents_dashboard(request: Request):

    db = SessionLocal()

    try:
        documents = (
            db.query(Document)
            .order_by(Document.created_at.desc())
            .all()
        )

        total_documents = len(documents)

    finally:
        db.close()

    return templates.TemplateResponse(
        request=request,
        name="documents/index.html",
        context={
            "request": request,
            "title": "Enterprise Document Center",
            "documents": documents,
            "stats": {
                "total_documents": total_documents,
            },
        },
    )
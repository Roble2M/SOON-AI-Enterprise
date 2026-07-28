from app.services.ai.workflow import ai_workflow_service

@router.post("/summary/{document_id}")
def summarize_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    return ai_workflow_service.generate_summary(
        document_id=document_id,
        db=db,
    )
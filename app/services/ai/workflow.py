from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.ai_analysis import AIAnalysis

from app.services.ai.document import document_service
from app.services.ai.summary import summary_service


class AIWorkflowService:

    def generate_summary(
        self,
        document_id: int,
        db: Session,
    ) -> dict:

        # 1. Find document
        document = (
            db.query(Document)
            .filter(Document.id == document_id)
            .first()
        )

        if not document:
            return {
                "success": False,
                "message": "Document not found"
            }

        # 2. Extract text
        document_text = document_service.extract_text(
            document.storage_path
        )

        # 3. Generate summary
        result = summary_service.summarize(document_text)

        if not result["success"]:
            return result

        # 4. Save analysis
        analysis = AIAnalysis(
            document_id=document.id,
            analysis_type="summary",
            result=result["summary"],
            model=result["model"],
            prompt_name="executive_summary.md",
        )

        db.add(analysis)
        db.commit()

        # 5. Return response
        return {
            "success": True,
            "document_id": document.id,
            "analysis_id": analysis.id,
            "summary": result["summary"],
        }


ai_workflow_service = AIWorkflowService()
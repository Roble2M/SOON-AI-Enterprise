from app.services.ai.document_loader import document_loader

text = document_loader.load(
    "app/static/uploads/documents/ef02b41ec80e4c16bba841e797eeef6d.docx"
)

print("=" * 60)
print(text[:1000])
print("=" * 60)
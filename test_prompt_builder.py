from app.services.ai.prompt_builder import prompt_builder

prompt = prompt_builder.build(
    user_prompt="Summarize the invoice.",

    document_context="""
Invoice Number : INV-001
Customer : BBANK
Amount : $15,000
""",

    search_results=[
        {
            "name": "BBANK INVOICE.docx"
        },
        {
            "name": "Invoice-O7GWFSUH.pdf"
        },
    ],
)

print("=" * 60)
print(prompt)
print("=" * 60)
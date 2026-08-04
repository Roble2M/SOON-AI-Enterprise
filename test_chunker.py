from app.services.ai.chunker import document_chunker


text = (
    "SOON AI Enterprise "
    * 500
)

chunks = document_chunker.chunk(text)

print("=" * 60)

print("Chunks:", len(chunks))

print("=" * 60)

for i, chunk in enumerate(chunks, 1):

    print(
        f"{i}. {len(chunk)} chars"
    )
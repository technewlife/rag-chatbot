"""Cái bẫy của gemini-embedding-2: gửi danh sách thì nhận về một vector."""
from rag import EMBED_MODEL, client

result = client.models.embed_content(model=EMBED_MODEL, contents=["chunk một", "chunk hai", "chunk ba"])
print("Gửi 3 chuỗi, nhận về", len(result.embeddings), "vector")

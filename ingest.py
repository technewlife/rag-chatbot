"""Giai đoạn Indexing: đọc tài liệu, cắt đoạn, tạo vector, lưu vào kho."""
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

from rag import collection, embed

CHUNK_SIZE = 350
CHUNK_OVERLAP = 60


def read_file(path: Path) -> str:
    if path.suffix == ".pdf":
        pages = [p.extract_text() or "" for p in PdfReader(path).pages]
        return "\n\n".join(pages)
    return path.read_text(encoding="utf-8")


splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=["\n## ", "\n\n", "\n", ". ", " "],
)

chunks, sources = [], []
for file in sorted(Path("data").iterdir()):
    if file.suffix in (".md", ".txt", ".pdf"):
        parts = splitter.split_text(read_file(file))
        chunks += parts
        sources += [file.name] * len(parts)
        print(f"{file.name}: {len(parts)} chunk")

# gemini-embedding-2 gộp danh sách thành một vector, nên phải gọi riêng từng chunk
vectors = [embed(f"title: {s} | text: {c}") for s, c in zip(sources, chunks)]

collection.upsert(
    ids=[f"{s}-{i}" for i, s in enumerate(sources)],
    documents=chunks,
    embeddings=vectors,
    metadatas=[{"source": s} for s in sources],
)
print(f"Đã lưu {collection.count()} chunk, mỗi chunk là vector {len(vectors[0])} số.")

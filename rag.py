"""Lõi RAG: embedding, retrieval và generation."""
import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # đọc GEMINI_API_KEY từ file .env

EMBED_MODEL = "gemini-embedding-2"
CHAT_MODEL = "gemini-3.5-flash-lite"
DIMENSIONS = 768     # vector càng dài càng tốn chỗ; 768 là đủ cho người mới
TOP_K = 3            # mỗi câu hỏi lấy 3 chunk gần nhất
THRESHOLD = 0.6      # đo thật: câu lạc đề chỉ được khoảng 0,57

# model hay quá tải giờ cao điểm: tự thử lại tối đa 5 lần
retry = types.HttpRetryOptions(attempts=5)
client = genai.Client(http_options=types.HttpOptions(retry_options=retry))
collection = chromadb.PersistentClient("vector_store").get_or_create_collection(
    "documents", configuration={"hnsw": {"space": "cosine"}}
)


def embed(text: str) -> list[float]:
    """Biến một chuỗi thành một vector."""
    result = client.models.embed_content(
        model=EMBED_MODEL,
        contents=text,
        config=types.EmbedContentConfig(output_dimensionality=DIMENSIONS),
    )
    return result.embeddings[0].values


def retrieve(question: str, k: int = TOP_K) -> list[dict]:
    """Tìm k chunk có ý nghĩa gần câu hỏi nhất."""
    vector = embed(f"task: question answering | query: {question}")
    found = collection.query(query_embeddings=[vector], n_results=k)
    rows = zip(found["documents"][0], found["metadatas"][0], found["distances"][0])
    return [
        {"text": text, "source": meta["source"], "score": round(1 - dist, 3)}
        for text, meta, dist in rows
    ]


SYSTEM_PROMPT = """Bạn là trợ lý nội bộ của công ty.
- Chỉ trả lời dựa trên phần CONTEXT người dùng gửi, không dùng kiến thức bên ngoài.
- Sau mỗi ý, ghi số chunk đã dùng, ví dụ [1].
- Nếu CONTEXT không có câu trả lời, nói: "Tài liệu không có thông tin này."
- Trả lời ngắn gọn bằng tiếng Việt."""


def build_prompt(question: str, chunks: list[dict]) -> str:
    """Ghép các chunk tìm được và câu hỏi thành một prompt."""
    lines = [f"[{i}] ({c['source']})\n{c['text']}" for i, c in enumerate(chunks, 1)]
    context = "\n\n".join(lines)
    return f"CONTEXT:\n{context}\n\nQUESTION: {question}"


def answer(question: str):
    """Trả về (các chunk đã dùng, luồng chữ trả lời)."""
    chunks = retrieve(question)
    if chunks[0]["score"] < THRESHOLD:
        return chunks, iter(["Tài liệu không có thông tin này."])
    stream = client.models.generate_content_stream(
        model=CHAT_MODEL,
        contents=build_prompt(question, chunks),
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT, temperature=0.2
        ),
    )
    return chunks, (part.text for part in stream if part.text)

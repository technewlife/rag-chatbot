"""Hỏi đáp ngay trong terminal. Gõ thoat để dừng."""
from rag import answer

while (question := input("\nBạn hỏi: ").strip()) != "thoat":
    chunks, stream = answer(question)
    print("Trợ lý: ", end="", flush=True)
    for text in stream:
        print(text, end="", flush=True)
    print("\nNguồn:")
    for i, c in enumerate(chunks, 1):
        print(f"  [{i}] {c['score']:.3f}  {c['source']}")

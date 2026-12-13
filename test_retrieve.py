"""Kiểm tra Retrieval, chưa cần LLM."""
from rag import retrieve

for c in retrieve("VPN không vào được thì sao?"):
    print(c["score"], c["source"], c["text"][:42].replace("\n", " "))

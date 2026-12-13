"""Nhìn vào kho xem có gì."""
from rag import collection

print(collection.count())
one = collection.get(limit=1, include=["documents", "metadatas"])
print(one["metadatas"][0])
print(one["documents"][0][:60])

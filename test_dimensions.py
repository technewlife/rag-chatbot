"""Đổi số chiều mà không nạp lại kho thì sao?"""
import rag

rag.DIMENSIONS = 1536
try:
    rag.retrieve("Nghỉ phép mấy ngày?")
except Exception as e:
    print(type(e).__name__ + ":", e)

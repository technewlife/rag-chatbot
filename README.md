# Chatbot RAG với Gemini API

Mã nguồn của video [Hướng dẫn xây chatbot RAG với Gemini API và Python](https://youtu.be/8BxbkVIn9jw) trên kênh [TechNewLife](https://www.youtube.com/@TechNewLife?sub_confirmation=1).

Phần giải thích ý tưởng bằng hình: [RAG cho người mới](https://youtu.be/EZykDv4yf2I).

## Chạy thử

1. Tạo môi trường ảo và cài thư viện:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Chép `.env.example` thành `.env`, dán khóa Gemini API của bạn vào. Không đưa file `.env` lên GitHub.

3. Nạp tài liệu trong `data/` vào kho vector, rồi mở giao diện chat:

```
python ingest.py
streamlit run app.py
```

Tài liệu trong `data/` là dữ liệu bịa cho công ty ví dụ "Mây Xanh". Các file `test_*.py` là những thử nghiệm trong video.

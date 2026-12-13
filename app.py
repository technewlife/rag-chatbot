"""Giao diện web: streamlit run app.py"""
import streamlit as st

from rag import answer, collection

st.set_page_config(page_title="Trợ lý Mây Xanh", page_icon="💬")
st.title("Trợ lý nội bộ Mây Xanh")
st.caption(f"Trả lời từ {collection.count()} chunk tài liệu, có ghi nguồn.")

if "messages" not in st.session_state:
    st.session_state.messages = []


def show_sources(chunks):
    with st.expander("Xem chunk đã dùng"):
        for i, c in enumerate(chunks, 1):
            st.markdown(f"**[{i}] {c['source']}** · score {c['score']:.3f}")
            st.text(c["text"])


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["text"])
        if "chunks" in msg:
            show_sources(msg["chunks"])

if question := st.chat_input("Hỏi về nghỉ phép, công tác phí, VPN..."):
    st.session_state.messages.append({"role": "user", "text": question})
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        chunks, stream = answer(question)
        text = st.write_stream(stream)
        show_sources(chunks)
    st.session_state.messages.append(
        {"role": "assistant", "text": text, "chunks": chunks}
    )

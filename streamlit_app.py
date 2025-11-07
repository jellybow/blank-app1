# ...existing code...
import streamlit as st
import random

st.set_page_config(page_title="로또(7개) 추첨기", layout="wide")
st.title("🎲 1~45 사이에서 랜덤으로 7개 추첨")

st.write("아래 버튼을 눌러 1부터 45까지 중에서 중복 없이 7개를 랜덤으로 추첨합니다.")

if "numbers" not in st.session_state:
    st.session_state.numbers = []

col1, col2 = st.columns([1, 1])
with col1:
    if st.button("추첨하기"):
        st.session_state.numbers = sorted(random.sample(range(1, 46), 7))
with col2:
    if st.button("초기화"):
        st.session_state.numbers = []

if st.session_state.numbers:
    cols = st.columns(7)
    style = (
        "display:flex;align-items:center;justify-content:center;"
        "width:80px;height:80px;border-radius:50%;"
        "background:#ffd166;color:#000;font-weight:700;font-size:24px;"
        "margin:6px;"
    )
    for i, n in enumerate(st.session_state.numbers):
        cols[i].markdown(f"<div style='{style}'>{n}</div>", unsafe_allow_html=True)

    st.write("정렬된 결과:", st.session_state.numbers)
# ...existing code...

import streamlit as st

st.title("버튼 트리거 예제")

prompt = st.text_input("질문 입력")

if st.button("LLM 호출"):
    st.write("LLM 응답 예시입니다.")
    st.write(f"입력한 질문: {prompt}")

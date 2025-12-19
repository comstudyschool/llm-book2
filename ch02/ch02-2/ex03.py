import streamlit as st

st.title("프롬프트 입력 예제")

user_input = st.text_input("한줄 질문 입력하세요.")
user_prompt = st.text_area("자유 형식 프롬프트 입력:")

st.header("입력 값 확인")
st.write(f"첫번째 입력 값: {user_input}")
st.write(user_prompt)
st.divider()


# app_no_function_calling.py
# Function Calling(도구 호출) 없이 실행되는 비교용 Streamlit 챗봇 예제

from openai import OpenAI
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_ai_response(messages):
    # tools 파라미터를 사용하지 않음(= Function Calling 비활성)
    return client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
    )

st.title("Chatbot (No Function Calling)")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {
            "role": "system",
            "content": "너는 도우미이다. 외부 함수나 도구를 호출할 수 없다. 사용자가 시간을 물어보면 일반적인 설명만 하고, 실제 현재 시각을 확정해서 말하지 않는다."
        }
    ]

# 이전 대화 출력
for msg in st.session_state.messages:
    if msg["role"] in ("assistant", "user"):
        st.chat_message(msg["role"]).write(msg.get("content", ""))

# 사용자 입력 처리
if user_input := st.chat_input():
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    # 단일 호출로 답변 생성(도구 호출 없음)
    resp = get_ai_response(st.session_state.messages)
    ai_msg = resp.choices[0].message

    st.session_state.messages.append(ai_msg.model_dump())
    st.chat_message("assistant").write(ai_msg.content)

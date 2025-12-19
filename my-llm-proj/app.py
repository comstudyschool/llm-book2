from gpt_functions import get_current_time, tools
from openai import OpenAI
from dotenv import load_dotenv
import os, json
import streamlit as st

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_ai_response(messages, tools=None):
    return client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        tools=tools,
    )

st.title("Function Calling Chatbot")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {
            "role": "system",
            "content": "너는 도우미이다. 시간이 필요하면 get_current_time 도구를 사용한다. 타임존이 명시되지 않으면 Asia/Seoul을 사용한다."
        }
    ]

for msg in st.session_state.messages:
    if msg["role"] in ("assistant", "user"):
        st.chat_message(msg["role"]).write(msg.get("content", ""))

if user_input := st.chat_input():
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    # 1차 호출
    resp1 = get_ai_response(st.session_state.messages, tools=tools)
    msg1 = resp1.choices[0].message

    # (A) tool_calls가 있든 없든, assistant 메시지를 대화 이력에 먼저 추가
    st.session_state.messages.append(msg1.model_dump())

    # tool_calls 처리
    if msg1.tool_calls:
        for tc in msg1.tool_calls:
            tool_name = tc.function.name
            args = json.loads(tc.function.arguments or "{}")

            if tool_name == "get_current_time":
                timezone = args.get("timezone", "Asia/Seoul")
                result = get_current_time(timezone=timezone)

                # (B) tool 결과는 role="tool"
                st.session_state.messages.append({
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": result
                })

        # 2차 호출: tool 결과를 바탕으로 최종 답변 생성
        resp2 = get_ai_response(st.session_state.messages, tools=tools)
        msg2 = resp2.choices[0].message
        st.session_state.messages.append(msg2.model_dump())
        st.chat_message("assistant").write(msg2.content)

    else:
        # tool 호출 없이 바로 답한 경우
        st.chat_message("assistant").write(msg1.content)

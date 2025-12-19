from gpt_functions import get_current_time, tools
from openai import OpenAI
from dotenv import load_dotenv
import os
import json

# ① 환경 변수 로드 및 OpenAI 클라이언트 생성
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def get_ai_response(messages, tools=None):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        tools=tools,
    )
    return response

# ② 초기 시스템 메시지 설정
messages = [
    {"role": "system", "content": "너는 사용자를 도와주는 상담사야."},
]

# ③ 터미널 기반 대화 루프
while True:
    user_input = input("사용자\t: ")

    if user_input == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    # ④ GPT에 질문 전달
    ai_response = get_ai_response(messages, tools=tools)
    ai_message = ai_response.choices[0].message

    # ⑤ GPT가 함수 호출을 요청한 경우
    tool_calls = ai_message.tool_calls
    if tool_calls:
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            tool_call_id = tool_call.id
            arguments = json.loads(tool_call.function.arguments)

            if tool_name == "get_current_time":
                messages.append({
                    "role": "function",
                    "tool_call_id": tool_call_id,
                    "name": tool_name,
                    "content": get_current_time(
                        timezone=arguments["timezone"]
                    ),
                })

        # ⑥ 함수 실행 결과를 반영하여 GPT에 재요청
        messages.append({
            "role": "system",
            "content": "이제 주어진 결과를 바탕으로 답변할 차례다."
        })
        ai_response = get_ai_response(messages, tools=tools)
        ai_message = ai_response.choices[0].message

    # ⑦ 최종 응답 출력
    messages.append(ai_message)
    print("AI\t: " + ai_message.content)

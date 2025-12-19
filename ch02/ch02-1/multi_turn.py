from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

# AI 응답 생성 함수
def get_ai_response(messages):
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.9,
        messages=messages,  # 누적된 전체 대화 전달
    )
    return response.choices[0].message.content  # 응답 본문 반환

# 초기 시스템 메시지 설정
messages = [
    {"role": "system", "content": "너는 사용자를 도와주는 상담사야."}
]

while True:
    user_input = input("사용자: ")

    if user_input == "exit":  # 종료 조건
        break

    messages.append({"role": "user", "content": user_input})  # 사용자 메시지 추가
    ai_response = get_ai_response(messages)  # 전체 대화를 기반으로 응답 생성
    messages.append({"role": "assistant", "content": ai_response})  # AI 응답 저장

    print("AI:", ai_response)

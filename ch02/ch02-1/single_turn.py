from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")  # 환경 변수에서 API 키 가져오기

client = OpenAI(api_key=api_key)  # 오픈AI 클라이언트 생성

while True:
    user_input = input("사용자: ")

    if user_input == "exit":  # 사용자가 exit를 입력하면 종료
        break

    # 과거 대화 내역은 전달하지 않고 현재 질문만 전송
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.9,
        messages=[
            {"role": "system", "content": "너는 사용자를 도와주는 상담사야."},
            {"role": "user", "content": user_input},
        ],
    )

    print("AI:", response.choices[0].message.content)

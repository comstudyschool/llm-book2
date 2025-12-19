from openai import OpenAI
from dotenv import load_dotenv
import os

# .env 파일에서 환경 변수 불러오기
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")  # 환경 변수에서 API 키 읽기

# OpenAI 클라이언트 생성
client = OpenAI(api_key=api_key)

def main():
    # 마법 거울 역할을 부여하고 한 번 질문을 보내는 테스트
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.9,
        messages=[
            {
                "role": "system",
                "content": (
                    "너는 백설공주 이야기 속의 마법 거울이야. "
                    "동화 속 마법 거울처럼 정직하게 답하지만, "
                    "너무 공격적이거나 무례한 표현은 피하고 친절하게 말해."
                ),
            },
            {
                "role": "user",
                "content": "세상에서 누가 제일 아름답니?",
            },
        ],
    )

    # 응답 메시지 출력
    print("AI:", response.choices[0].message.content)

if __name__ == "__main__":
    main()

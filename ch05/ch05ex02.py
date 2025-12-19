from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chat_streaming():
    question = input("AI에게 물어볼 내용을 입력하세요: ")

    stream = client.chat.completions.create(
        model="gpt-4o-mini",
        stream=True,
        messages=[
            {"role": "system", "content": "당신은 친절한 AI 강사입니다."},
            {"role": "user", "content": question}
        ]
    )

    print("\n[AI 응답 - 스트리밍 출력]")
    full_text = ""

    for chunk in stream:
        delta = chunk.choices[0].delta
        content = getattr(delta, "content", None)
        if content:
            full_text += content
            print(content, end="", flush=True)

    # 필요하다면 전체 응답을 파일로 저장
    with open("stream_output.txt", "w", encoding="utf-8") as f:
        f.write(full_text)

if __name__ == "__main__":
    chat_streaming()

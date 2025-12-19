from openai import OpenAI
from dotenv import load_dotenv
import os
from file_utils import load_text, clean_text

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_file(path: str) -> str:
    text = load_text(path)
    text = clean_text(text)

    prompt = f"""
다음 글의 내용을 핵심만 정리하여 5줄 이내로 요약하시오.
가능하면 문단 형식으로 자연스럽게 작성하시오.

본문:
{text}
"""
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "당신은 전문 요약 도우미입니다."},
            {"role": "user", "content": prompt}
        ]
    )
    return resp.choices[0].message.content

if __name__ == "__main__":
    result = summarize_file("article.txt")
    print("\n[요약 결과]")
    print(result)

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_ad_copies(product: str, message: str, n: int = 5):
    """하나의 제품 정보로 광고 문구 n개를 생성합니다."""
    prompt = f"""
당신은 디지털 마케팅 카피라이터입니다.
다음 정보를 바탕으로 서로 다른 스타일의 광고 문구를 {n}개 작성하시오.

제품/서비스: {product}
핵심 메시지: {message}

조건:
- 각 광고 문구는 2문장 이내로 작성
- 문체와 표현은 서로 다르게 변형
- 번호를 붙여서 출력
"""

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.9,  # 다양성을 높이기 위해 다소 높게 설정
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return resp.choices[0].message.content

if __name__ == "__main__":
    product = input("제품/서비스 이름: ")
    message = input("핵심 메시지: ")

    ads = generate_ad_copies(product, message, n=5)
    print("\n[광고 문구 5종 생성 결과]")
    print(ads)

from openai import OpenAI
from dotenv import load_dotenv
import os

# ① 환경 변수 로드
load_dotenv()

# ② OpenAI 클라이언트 생성
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_ad_copies_loop(product: str, message: str, n: int = 5):
    """동일한 상품 정보를 기반으로 서로 다른 광고 문구를 여러 개 생성합니다."""
    results = []

    base_prompt = f"""
당신은 디지털 마케팅 카피라이터입니다.
다음 정보를 바탕으로 짧은 광고 문구를 한 개 작성하시오.

제품/서비스: {product}
핵심 메시지: {message}

조건:
- 2문장 이내
- 이전 문구와는 다른 표현 사용
"""

    for i in range(n):
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0.9,
            messages=[
                {"role": "user", "content": base_prompt}
            ]
        )

        # 최신 라이브러리 기준: 속성 접근
        text = resp.choices[0].message.content
        results.append(text)

    return results


if __name__ == "__main__":
    # ③ 테스트용 입력값 정의
    product = "AI 기반 실무 교육 과정"
    message = "비전공자도 현장에서 바로 활용할 수 있는 실습 중심 교육"

    copies = generate_ad_copies_loop(product, message, n=5)

    print("\n=== 광고 문구 생성 결과 ===")
    for i, c in enumerate(copies, start=1):
        print(f"\n[{i}번 광고 문구]")
        print(c)

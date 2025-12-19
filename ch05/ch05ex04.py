from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_multiple(prompt: str, n: int = 5, temperature: float = 0.9):
    """같은 프롬프트를 여러 번 실행하여 다양한 버전의 결과를 생성합니다."""
    results = []

    for i in range(n):
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}]
        )
        results.append(resp.choices[0].message.content)

    return results

if __name__ == "__main__":
    prompt = "AI 교육 프로그램을 홍보하는 짧은 광고 문구를 한 문장으로 작성하시오."
    outputs = generate_multiple(prompt, n=5)

    print("\n=== 다중 결과 생성 ===")
    for i, text in enumerate(outputs, 1):
        print(f"\n[{i}] {text}")

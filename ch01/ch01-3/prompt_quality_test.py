# prompt_quality_test.py

from dotenv import load_dotenv
from openai import OpenAI

# 환경 변수 로드입니다.
load_dotenv()

client = OpenAI()

# 3단계: 예시(few-shot) 제공
prompt_stage3 = """
다음 예시처럼 bullet 구조를 유지하라.

예시:
- 핵심 1: 기술 변화 대응
- 핵심 2: 문제 해결 역량 향상

위 예시 스타일을 참고하여 AI 교육의 필요성을 3가지로 작성하라.
"""
prompts = [
    "AI 교육의 필요성을 설명하라.", 
    "AI 교육의 필요성을 세 가지 bullet 형식으로 요약하라.", prompt_stage3]

MODEL_NAME = "gpt-4.1-mini"

for idx, p in enumerate(prompts, start=1):
    print(f"\n=== 단계 {idx} 출력 ===\n")
    print("입력 프롬프트:")
    print(p)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": p}],
        temperature=0.3
    )

    print("\n출력 결과:")
    print(response.choices[0].message.content)


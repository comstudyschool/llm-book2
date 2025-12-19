# prompt_structure_test.py

from dotenv import load_dotenv
from openai import OpenAI

# 환경 변수 로드입니다.
load_dotenv()

client = OpenAI()

MODEL_NAME = "gpt-4.1-mini"
prompt = [
    "AI 교육의 필요성을 설명하라.",
    "AI 교육의 필요성을 세 가지 핵심 이유로 bullet 형식으로 작성하라.",
    "AI 교육 전문가의 관점에서 고등학생에게 설명하듯 쉽게 설명하라."
]

for idx, p in enumerate(prompt) :    
    print(f":::: {idx+1}번째 프롬프트 출력 결과 ::::")
    
    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.4,
        messages=[
            {"role":"system", "content":"AI 교육 박사급 전문가이다."},
            {"role":"user", "content":p}]
    )
    
    print(response.choices[0].message.content)

# llm_utils.py
from openai import OpenAI
from dotenv import load_dotenv
import time
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_llm_step0(prompt: str,
            model: str = "gpt-4o-mini",
            temperature: float = 0.7) -> str:
    """단일 프롬프트를 받아 LLM 응답 텍스트를 반환하는 기본 함수입니다."""
    resp = client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content


def ask_llm(prompt: str,
            model: str = "gpt-4o-mini",
            temperature: float = 0.7,
            max_retries: int = 3,
            retry_delay: float = 2.0) -> str:
    """LLM 호출에 대한 기본 함수로, 예외 처리와 재시도 로직을 포함합니다."""
    for attempt in range(max_retries + 1):
        print(">>>>>>>>>>>>>>> attempt: ", attempt)
        try:
            a = max_retries / attempt # 강제로 오류 발생 시킴
            resp = client.chat.completions.create(
                model=model,
                temperature=temperature,
                messages=[{"role": "user", "content": prompt}]
            )
            return resp.choices[0].message.content
        except Exception as e:
            print(f"[오류 발생] 시도 {attempt}/{max_retries}: {e}")
            if attempt == max_retries:
                return "죄송합니다. 현재 AI 응답을 가져오는 데 실패했습니다. 잠시 후 다시 시도해 주세요."
            time.sleep(retry_delay)
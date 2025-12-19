from openai import OpenAI
from dotenv import load_dotenv
import os

from prompt_templates import AD_PROMPT, YOUTUBE_PROMPT, SNS_PROMPT

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_content(product: str, message: str) -> dict:
    """제품/메시지를 받아 광고, 유튜브, SNS 콘텐츠를 한 번에 생성합니다."""
    contents = {}

    def ask(prompt: str) -> str:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return resp.choices[0].message.content

    ad_prompt = AD_PROMPT.format(product=product, message=message)
    yt_prompt = YOUTUBE_PROMPT.format(product=product, message=message)
    sns_prompt = SNS_PROMPT.format(product=product, message=message)

    contents["ad"] = ask(ad_prompt)
    contents["youtube"] = ask(yt_prompt)
    contents["sns"] = ask(sns_prompt)

    return contents


if __name__ == "__main__":
    product = input("제품/서비스 이름을 입력하세요: ")
    message = input("핵심 메시지를 한 줄로 입력하세요: ")

    result = generate_content(product, message)

    print("\n[광고 문구]\n", result["ad"])
    print("\n[유튜브 스크립트]\n", result["youtube"])
    print("\n[SNS 게시글]\n", result["sns"])

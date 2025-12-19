from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

topic = input("설명할 주제를 입력하세요: ")
role1 = input("첫번째 역할을 입력하세요: ")
role2 = input("두번째 역할을 입력하세요: ")
role3 = input("세번째 역할을 입력하세요: ")

roles = [
    f"당신은 {role1}입니다.",
    f"당신은 {role2}입니다.",
    f"당신은 {role3}입니다."
]

for r in roles:
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": r},
            {"role": "user", "content": f"{topic}를 설명하시오."}
        ]
    )

    print("\n======================================")
    print(f"[Role 적용] {r}")
    print("--------------------------------------")
    print(resp.choices[0].message.content)

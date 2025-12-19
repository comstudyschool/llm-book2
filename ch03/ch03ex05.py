from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

example_style = """
예시 문체:
'간결하고 직접적인 설명을 통해 독자가 핵심 내용을 빠르게 이해하도록 돕는다.'
"""

task = "생성형 AI의 장점을 같은 문체로 한 문단 작성하시오."

resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": example_style + "\n" + task}
    ]
)

print("\n[출력 결과]")
print(resp.choices[0].message.content)

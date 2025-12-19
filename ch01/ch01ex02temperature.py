'''
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

question = "AI가 사회를 어떻게 변화시킬까요? (5줄로 요약하세요)"
model="gpt-4.1-nano"
messages=[{"role":"user", "content":question}]
temperature=0

response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=temperature
)

print(response.choices[0].message.content)
'''

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

question = "AI가 사회를 어떻게 변화시킬까요? (3줄로 요약하세요)"
model="gpt-4.1-nano"
messages=[{"role":"user", "content":question}]

for temp in [0, 0.7, 1.2] :
    print("\n:::::: ",temp," ::::::")
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temp
    )
    print(response.choices[0].message.content)

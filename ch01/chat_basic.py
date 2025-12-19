from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "당신은 친절한 상담사입니다."},
        {"role": "user", "content": "친구와 싸웠는데 어떻게 해야 하나요?"}
    ]
)

print(response.choices[0].message.content)


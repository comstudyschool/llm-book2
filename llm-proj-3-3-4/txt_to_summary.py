import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY가 설정되지 않았습니다. (.env 확인)")

client = OpenAI(api_key=api_key)

MAX_CHARS = 12000  # 초보 단계에서는 길이 초과를 막기 위해 상한을 둠

def build_prompt(txt: str) -> str:
    return f"""
너는 다음 글을 요약하는 AI 연구원이다.
아래 텍스트를 읽고, 반드시 지정된 출력 형식으로 작성하라.

[출력 형식]
# 제목
## 저자의 문제 인식 및 주장 (10문장 이내)
## 핵심 요약 (불릿 7개)
- ...
## 키워드 (5개, 쉼표로)
키워드1, 키워드2, 키워드3, 키워드4, 키워드5

[규칙]
- 원문에 없는 내용을 만들지 마라.
- 불필요한 수식어를 줄이고 간결하게 작성하라.

============== 이하 텍스트 ==============

{txt}
""".strip()

def summarize_txt(txt_path: str) -> str:
    with open(txt_path, "r", encoding="utf-8") as f:
        txt = f.read()

    txt = txt[:MAX_CHARS]  # 길이 초과 방지(간단·안정 우선)

    prompt = build_prompt(txt)
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.2,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content

def main() -> None:
    txt_path = input("요약할 TXT 경로를 입력하세요:\n> ").strip()
    if not os.path.exists(txt_path):
        print("TXT 파일을 찾을 수 없습니다.")
        return

    out_path = input("요약 저장 경로(예: chap04/output/summary.md):\n> ").strip()
    if not out_path:
        print("저장 경로가 비어 있습니다.")
        return

    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    summary = summarize_txt(txt_path)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(summary)

    print(f"[완료] 저장: {out_path}")

if __name__ == "__main__":
    main()

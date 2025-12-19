from openai import OpenAI
from dotenv import load_dotenv
import os

# 1. 환경 변수 로드 및 클라이언트 생성 (한 번만 수행)
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY가 설정되지 않았습니다.")

client = OpenAI(api_key=api_key)


def ask_question():
    """일반 질의응답 기능입니다."""
    question = input("\n[질문] 내용을 입력하세요:\n> ")
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "당신은 친절한 질의응답 도우미입니다."},
            {"role": "user", "content": question},
        ],
    )
    print("\n[질문 응답]")
    print(resp.choices[0].message.content)


def summarize_text():
    """텍스트 요약 기능입니다."""
    text = input("\n[요약] 텍스트를 입력하세요:\n> ")
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "당신은 전문 요약 도우미입니다."},
            {"role": "user", "content": f"다음을 3줄로 요약하시오:\n{text}"},
        ],
    )
    print("\n[요약 결과]")
    print(resp.choices[0].message.content)


def rewrite_sentence():
    """문장 스타일 변환 기능입니다."""
    sentence = input("\n[문장 변환] 문장을 입력하세요:\n> ")
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "당신은 글쓰기 스타일 전문가입니다."},
            {
                "role": "user",
                "content": (
                    "다음 문장을 더 부드럽고 자연스러운 존댓말 문장으로 수정하시오:\n"
                    f"{sentence}"
                ),
            },
        ],
    )
    print("\n[변환 결과]")
    print(resp.choices[0].message.content)


def main():
    while True:
        print("\n=== LLM 텍스트 도구 ===")
        print("1. 일반 질의응답")
        print("2. 텍스트 요약")
        print("3. 문장 스타일 변환")
        print("0. 종료")

        choice = input("메뉴 번호를 선택하세요: ")

        if choice == "1":
            ask_question()
        elif choice == "2":
            summarize_text()
        elif choice == "3":
            rewrite_sentence()
        elif choice == "0":
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 입력입니다. 다시 선택하세요.")


if __name__ == "__main__":
    main()

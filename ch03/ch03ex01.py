from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY가 설정되지 않았습니다.")

client = OpenAI(api_key=api_key)

# 세부 기능 함수 구현
def ask_question() :
    print("=== 일반 질의응답 기능입니다. ===")
    # 1. 질문 입력 받기
    # 2. OpenAI API로 LLM에 질문을 요청
    # 3. 질문의 결과를 response에 받아서 응답결과를 출력 해본다.
    question = input("\n[질문] 무엇이 궁금하세요?")
    # RIO 구조로 질의 응답 한다.
    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = [
            {"role":"system", "content":"당신은 친절한 질의응답 도우미입니다."}, # 임무 (Role)
            {"role":"user", "content":question}, # 지시 (Instruction)
        ]
    )
    print("\n[질의 응답]")
    # assistnet
    print(response.choices[0].message.content) # 응답 (Output)
    

def summarize_text() :
    print("=== 텍스트 요약 기능입니다. ===")
    question = input("\n[질문] 무엇에 대하여 요약 할까요?")
    # RIO 구조로 질의 응답 한다.
    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = [
            {"role":"system", "content":"당신은 요약 도우미입니다."}, # 임무 (Role)
            {"role":"user", "content":"응답을 3줄로 요약하시오. 응답은 각각 1) 2) 3) 번호를 붙여주세요. " + question}, # 지시 (Instruction)
        ]
    )
    print("\n[질의 응답]")
    # assistnet
    print(response.choices[0].message.content) # 응답 (Output)


def rewrite_sentence() :
    print("=== 문장 스타일 변환 기능입니다. ===")
    question = input("\n[질문] 존댓말로 변경하고 싶은 문장을 입력하세요. ")
    # RIO 구조로 질의 응답 한다.
    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = [
            {"role":"system", "content":"너는 글쓰기 스타일전문가이다."}, # 임무 (Role)
            {"role":"user", "content":"다음 문장을 더 부드럽고 자연스러운 존댓말 문장으로 바꿔 줘. " + question}, # 지시 (Instruction)
        ]
    )
    print("\n[질의 응답]")
    # assistnet
    print(response.choices[0].message.content) # 응답 (Output)

def main():
    while True:
        print("\n=== LLM 텍스트 도구 ===")
        print("1. 일반 질의응답")
        print("2. 텍스트 요약")
        print("3. 문장 스타일 변환")
        print("0. 종료")

        choice = input("메뉴 번호를 선택하세요: ")
        # print(f"입력 된 choice의 타입은 {type(choice)}입니다.") # <class 'str'>
        if choice == "1" :
            ask_question()         
        elif choice == "2" :
            summarize_text()  
        elif choice == "3" :
            rewrite_sentence()
        elif choice == "0":
            print("프로그램을 종료합니다!")
            break
        else :
            print("선택 한 메뉴는 없습니다!")
        

if __name__ == "__main__":
    main()

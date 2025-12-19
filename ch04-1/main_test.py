# 다른 파일의 모듈을 import 하기
from llm_utils import ask_llm


def main() :
    # question = "생성형 AI의 특징 3가지를 설명 하시오."
    question = input("무엇이든 물어보세요: ")
    answer = ask_llm(prompt=question, temperature=0.3)
    print("\n[AI 응답]")
    print(answer)


if __name__ == "__main__" :
    main()

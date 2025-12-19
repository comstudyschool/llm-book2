from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key=os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

def moderate_input(text: str) -> bool:
    # 1) 입력 내용의 안정성 검사 (moderations api, omni-moderation-latest 사용)
    # https://platform.openai.com/docs/guides/moderation#page-top
    response = client.moderations.create(
        model="omni-moderation-latest",
        input=text,
    )

    flagged = response.results[0].flagged
    return flagged

def genetate_multi_format(prompt: str) -> str :
    print("==== 멀티 포맷 콘텐츠 생성 ====")
    """하나의 프롬프트로 광고, 유튜브 스크립트, SNS 문구를 한 번에 생성합니다."""
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=f"""
다음 제품/서비스 설명을 바탕으로 멀티포맷 콘텐츠를 생성하라.

[설명]
{prompt}

[요구사항]
1) 15초 분량 광고 카피
2) 유튜브 영상 스크립트(약 1분)
3) 인스타그램용 짧은 SNS 문구 3개

각 항목을 번호를 붙여서 구분해서 작성하라.
"""
    )
    return response.output_text
    
# 3. Embedding 생성 함수(향후 RAG, 추천용)
def create_embedding(text: str):
    """입력 텍스트를 벡터로 변환합니다."""
    emb = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    vector = emb.data[0].embedding
    print("▶ Embedding 벡터 길이:", len(vector))
    return vector


# 4. TTS: 텍스트를 음성 파일로 저장
def text_to_speech(text: str, filename: str = "agent_output.mp3"):
    """텍스트를 음성으로 변환하여 mp3 파일로 저장합니다."""
    speech = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="alloy",
        input=text
    )
    speech.stream_to_file(filename)
    print(f"▶ 음성 파일 생성 완료: {filename}")


# 5. Whisper: 음성 파일을 다시 텍스트로 변환
def speech_to_text(filename: str = "agent_output.mp3") -> str:
    """mp3 음성 파일을 Whisper로 텍스트로 변환합니다."""
    with open(filename, "rb") as audio_file:
        result = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
        )
    print("▶ Whisper 변환 결과:", result.text)
    return result.text


def main():
    print("==== AI Agent 통합 데모 ====")
    user_prompt = input("제품/서비스를 한줄로 설명해 보세요:")
    
    # 1) 입력 안정성 검사
    # 문제가 있다면  True이다.
    if moderate_input(user_prompt) :
        print("경고: 해당 내용에 정책상 문제가 포함 되어 있어서 종료합니다!")
        return
    
    print("통과: 계속 진행 합니다.")
    
    # 2) 멀티포맷 콘텐츠 생성
    multi_output = genetate_multi_format(user_prompt)
    print("\n 멀티 포맷 생성 결과")
    print(multi_output)
    
    # 3) Embedding 생성 (벡터 길이만 확인)
    create_embedding(user_prompt)
    
    # 4) 생성된 멀티포맷 결과를 음성으로 저장(TTS)
    text_to_speech(multi_output, "agent_output.mp3")
    
    # 5) 저장된 음성을 다시 텍스트로 복원(Whisper)
    speech_to_text("agent_output.mp3")
    

# 다른 파일에서 import 했을때 자동 실행 되는것을 방지 하는것
if __name__ == "__main__" :
    main()

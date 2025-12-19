"""
SNS 콘텐츠 자동 생성기 프로토타입 (6.3.3 요구사항 반영)

실행 방법
- (.venv) D:\...\ch04> python sns_generator_prototype.py

필수 준비
- pip install openai python-dotenv
- .env 파일에 OPENAI_API_KEY=... 설정
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List
import json
import os
import re

from dotenv import load_dotenv
from openai import OpenAI


# 0) 환경 구성
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY가 설정되어 있지 않습니다. .env 파일을 확인해 주세요.")

client = OpenAI(api_key=API_KEY)


# 1) 입력 데이터 모델
@dataclass
class SNSInput:
    product: str                 # 제품/서비스명
    message: str                 # 핵심 메시지
    audience: str                # 대상 고객층
    emotion: str                 # 강조 감성(친근함/트렌디함/감성적/전문적 등)
    platform: str = "Instagram"  # Instagram / TikTok / X
    hashtag_count: int = 7       # 5~10 권장


# 2) LLM 호출 유틸
def ask_llm(prompt: str, model: str = "gpt-4o-mini", temperature: float = 0.9) -> str:
    resp = client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}],
    )
    return (resp.choices[0].message.content or "").strip()


# 3) JSON 파싱(코드블록 포함 가능성 대응)
def extract_json_object(text: str) -> Dict[str, Any]:
    text = text.strip()

    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*\s*", "", text)
        text = re.sub(r"\s*```$", "", text)

    m = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if not m:
        raise ValueError("JSON 객체를 찾지 못했습니다.")
    return json.loads(m.group(0))


# 4) 생성 프롬프트(구조화 출력 강제: JSON)
def build_sns_prompt(data: SNSInput) -> str:
    # 플랫폼별 길이/리듬 가이드(프로토타입 수준)
    platform_guide = {
        "Instagram": "1~3문장, 공감/감성 문장 + 가독성 좋은 리듬",
        "TikTok": "짧고 강한 훅(첫 문장) + 구어체/트렌디한 말투",
        "X": "매우 간결, 한 줄 훅 중심, 불필요한 수식 최소화",
    }
    guide = platform_guide.get(data.platform, platform_guide["Instagram"])

    return f"""
당신은 SNS 콘텐츠 카피라이터입니다.
아래 입력을 바탕으로 {data.platform}에 최적화된 SNS 게시글을 작성합니다.

[입력]
- 제품/서비스: {data.product}
- 핵심 메시지: {data.message}
- 대상 고객층: {data.audience}
- 강조 감성: {data.emotion}
- 플랫폼: {data.platform}
- 해시태그 개수: {data.hashtag_count}개(5~10 사이 권장)

[출력 구조]
- post: 본문 텍스트(1~3문장)
- hashtags: 해시태그 리스트(문자열 배열, {data.hashtag_count}개)

[요구사항]
- 출력은 반드시 JSON 1개만 반환합니다.
- JSON 키는 post, hashtags 2개만 사용합니다.
- post의 첫 문장은 스크롤을 멈추게 할 만큼 강렬하거나 공감 가능한 문장입니다.
- post는 {guide} 기준을 따릅니다.
- hashtags는 본문과 연관된 키워드 중심으로 생성합니다.
- 해시태그는 '#' 포함 문자열로 작성합니다.
- 과도한 설명, 불필요한 정보는 배제합니다.
- 대상 고객({data.audience})에 맞는 단어와 톤을 유지합니다.

[출력 예시]
{{
  "post": "본문 텍스트",
  "hashtags": ["#키워드1", "#키워드2", "#키워드3", "#키워드4", "#키워드5"]
}}
""".strip()


# 5) 후처리: 줄바꿈/공백 정리 + 해시태그 정제(중복/너무 일반적 제거)
GENERIC_HASHTAGS = {
    "#좋아요", "#팔로우", "#맞팔", "#일상", "#데일리", "#소통", "#감성", "#인스타", "#insta", "#follow"
}

def refine_sns(output: Dict[str, Any], hashtag_count: int) -> Dict[str, Any]:
    post = (output.get("post") or "").strip()
    hashtags = output.get("hashtags") or []

    # post 정리: 공백/개행 과다 제거
    post = re.sub(r"[ \t]+", " ", post).strip()
    post = re.sub(r"\n{3,}", "\n\n", post).strip()

    # hashtags 정리
    if not isinstance(hashtags, list):
        hashtags = []

    cleaned: List[str] = []
    seen = set()

    for tag in hashtags:
        if not isinstance(tag, str):
            continue
        t = tag.strip()
        if not t:
            continue
        if not t.startswith("#"):
            t = "#" + re.sub(r"\s+", "", t)
        t = re.sub(r"\s+", "", t)

        # 너무 일반적인 태그 제거
        if t in GENERIC_HASHTAGS:
            continue

        # 중복 제거(대소문자 무시)
        key = t.lower()
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(t)

    # 권장 개수에 맞추기(프로토타입: 부족하면 추가 생성 없이 그대로, 많으면 컷)
    if len(cleaned) > hashtag_count:
        cleaned = cleaned[:hashtag_count]

    return {"post": post, "hashtags": cleaned}


# 6) 평가(evaluator): 간결성/감성 전달/플랫폼 적합성/첫 문장 훅 점수화
def build_eval_prompt(data: SNSInput, sns: Dict[str, Any]) -> str:
    return f"""
당신은 SNS 콘텐츠 평가자입니다.
아래 게시글을 기준에 따라 점수화합니다.

[입력]
- 제품/서비스: {data.product}
- 핵심 메시지: {data.message}
- 대상 고객층: {data.audience}
- 강조 감성: {data.emotion}
- 플랫폼: {data.platform}

[콘텐츠]
- post: {sns.get("post","")}
- hashtags: {sns.get("hashtags",[])}

[평가 기준]
- conciseness(간결성): 0~10
- emotional_fit(감성 적합성): 0~10
- platform_fit(플랫폼 적합성): 0~10
- hook_strength(첫 문장 훅): 0~10
- total: 합계(0~40)

[출력 형식]
반드시 JSON 1개만 반환합니다.
{{
  "conciseness": 0,
  "emotional_fit": 0,
  "platform_fit": 0,
  "hook_strength": 0,
  "total": 0,
  "comment": "개선 포인트 1~2문장"
}}
""".strip()


def evaluate_sns(data: SNSInput, sns: Dict[str, Any], model: str = "gpt-4o-mini") -> Dict[str, Any]:
    raw = ask_llm(build_eval_prompt(data, sns), model=model, temperature=0.2)
    score = extract_json_object(raw)

    for k in ["conciseness", "emotional_fit", "platform_fit", "hook_strength", "total"]:
        if k not in score:
            score[k] = 0
    try:
        score["total"] = int(score.get("total", 0))
    except Exception:
        score["total"] = 0

    return score


# 7) Multi-sample 생성 + 평가 + 최고점 선택
def generate_sns_multi(data: SNSInput, n: int = 5) -> Dict[str, Any]:
    candidates: List[Dict[str, Any]] = []

    for i in range(1, n + 1):
        raw = ask_llm(build_sns_prompt(data), temperature=0.9)
        try:
            sns = extract_json_object(raw)
            sns = refine_sns(sns, data.hashtag_count)
        except Exception:
            sns = refine_sns({"post": "", "hashtags": []}, data.hashtag_count)

        scores = evaluate_sns(data, sns)
        candidates.append({"rank": i, "sns": sns, "scores": scores})

    best = max(candidates, key=lambda x: int(x["scores"].get("total", 0)))

    return {
        "input": {
            "product": data.product,
            "message": data.message,
            "audience": data.audience,
            "emotion": data.emotion,
            "platform": data.platform,
            "hashtag_count": data.hashtag_count,
        },
        "best": best,
        "candidates": candidates,
    }


# 8) 콘솔 출력
def print_result(result: Dict[str, Any]) -> None:
    best = result["best"]["sns"]
    scores = result["best"]["scores"]

    print("\n[sns]")
    print(f'post: "{best["post"]}"')
    print(f'hashtags: {best["hashtags"]}')

    print("\n[scores]")
    print(
        f'conciseness={scores.get("conciseness")}, '
        f'emotional_fit={scores.get("emotional_fit")}, '
        f'platform_fit={scores.get("platform_fit")}, '
        f'hook_strength={scores.get("hook_strength")}, '
        f'total={scores.get("total")}'
    )
    if scores.get("comment"):
        print(f'comment: "{scores.get("comment")}"')

    print("\n[all candidates]")
    for item in result["candidates"]:
        sns = item["sns"]
        sc = item["scores"]
        print(f'\n- 후보 #{item["rank"]} (total={sc.get("total")})')
        print(f'  post: {sns["post"]}')
        print(f'  hashtags: {sns["hashtags"]}')


# 9) 메인
if __name__ == "__main__":
    print("SNS 콘텐츠 자동 생성기(프로토타입)입니다.")

    product = input("제품/서비스명: ").strip() or "AI 학습 플랫폼"
    message = input("핵심 메시지: ").strip() or "작심삼일로 끝나지 않는 10분 학습 루틴을 만들 수 있습니다."
    audience = input("대상 고객층(예: 초보/직장인/학생): ").strip() or "초보 학습자"
    emotion = input("강조 감성(친근함/트렌디함/감성적/전문적): ").strip() or "감성적"
    platform = input("플랫폼(Instagram/TikTok/X): ").strip() or "Instagram"

    cnt_str = input("해시태그 개수(5~10, 기본 7): ").strip()
    hashtag_count = int(cnt_str) if cnt_str.isdigit() else 7
    hashtag_count = max(5, min(10, hashtag_count))

    data = SNSInput(
        product=product,
        message=message,
        audience=audience,
        emotion=emotion,
        platform=platform,
        hashtag_count=hashtag_count,
    )

    n_str = input("몇 개 후보를 생성하시겠습니까? (기본 5): ").strip()
    n = int(n_str) if n_str.isdigit() else 5

    result = generate_sns_multi(data, n=n)

    save = input("결과를 JSON 파일로 저장하시겠습니까? (y/N): ").strip().lower()
    if save == "y":
        out_path = "sns_result.json"
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"저장 완료: {out_path}")

    print_result(result)

# file_utils.py
def load_text(path: str) -> str:
    """텍스트 파일을 읽어 하나의 문자열로 반환합니다."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return text

def clean_text(text: str) -> str:
    """불필요한 공백과 개행을 정리합니다."""
    # 양쪽 공백 제거
    text = text.strip()
    # 연속 개행을 하나로 줄이기
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    return text

if __name__ == "__main__":
    raw = load_text("article.txt")
    cleaned = clean_text(raw)
    print(cleaned[:500])  # 앞부분 500자만 미리보기

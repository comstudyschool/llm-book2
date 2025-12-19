import os

# PyMuPDF import 호환 처리(환경에 따라 pymupdf / fitz가 다를 수 있음)
try:
    import pymupdf as fitz  # 최신 권장 방식
except Exception:
    import fitz  # 구버전 호환

def pdf_to_text_basic(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    return full_text

def main() -> None:
    pdf_path = input("PDF 경로를 입력하세요:\n> ").strip()
    if not os.path.exists(pdf_path):
        print("PDF 파일을 찾을 수 없습니다.")
        return

    out_dir = input("출력 폴더(예: chap04/output):\n> ").strip() or "chap04/output"
    os.makedirs(out_dir, exist_ok=True)

    base = os.path.splitext(os.path.basename(pdf_path))[0]
    txt_path = os.path.join(out_dir, f"{base}.txt")

    text = pdf_to_text_basic(pdf_path)

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"[완료] 저장: {txt_path}")

if __name__ == "__main__":
    main()

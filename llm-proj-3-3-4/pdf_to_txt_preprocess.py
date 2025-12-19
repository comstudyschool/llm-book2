import os

try:
    import pymupdf as fitz
except Exception:
    import fitz

HEADER_HEIGHT = 80
FOOTER_HEIGHT = 80
PAGE_SEP = "\n[PAGE_BREAK]\n"

def pdf_to_text_preprocessed(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    full_text = ""

    for page in doc:
        rect = page.rect
        body = page.get_text(
            clip=(0, HEADER_HEIGHT, rect.width, rect.height - FOOTER_HEIGHT)
        )
        full_text += body + PAGE_SEP

    return full_text

def main() -> None:
    pdf_path = input("PDF 경로를 입력하세요:\n> ").strip()
    if not os.path.exists(pdf_path):
        print("PDF 파일을 찾을 수 없습니다.")
        return

    out_dir = input("출력 폴더(예: chap04/output):\n> ").strip() or "chap04/output"
    os.makedirs(out_dir, exist_ok=True)

    base = os.path.splitext(os.path.basename(pdf_path))[0]
    txt_path = os.path.join(out_dir, f"{base}_with_preprocessing.txt")

    text = pdf_to_text_preprocessed(pdf_path)

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"[완료] 저장: {txt_path}")

if __name__ == "__main__":
    main()

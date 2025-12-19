# prompt_templates.py

AD_TEMPLATE = """
제품명: {product}
핵심 메시지: {message}
문체: {tone}

아래 형식으로 광고 문구를 2개 생성하시오.
1) 헤드라인
2) 보조 설명
3) CTA
"""

YOUTUBE_SCRIPT_TEMPLATE = """
주제: {topic}
형식:
[도입]
[본론]
[엔딩]
각 섹션을 1~2문장씩 간결하게 작성하시오.
"""

SNS_TEMPLATE = """
주제: {topic}
톤: {tone}
조건:
- 2~3문장
- 마지막 줄에 해시태그 5개

이 조건에 맞는 SNS 글을 작성하시오.
"""

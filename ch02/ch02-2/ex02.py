import streamlit as st

st.title("LLM 실습용 Streamlit 기본 화면")
st.header("1. 텍스트 출력 예제")
st.write("이 영역은 설명, 결과 출력, LLM 응답 표시 등에 사용됩니다.")
st.divider()

st.write("아래 영역")

# 마크다운 함수도 존재한다. 
st.markdown("---")
st.markdown("# 1. 큰 제목")
st.markdown("## 1.1 중간 제목")
st.markdown("### 1.1.1 작은 제목")
st.markdown("- 목록 1")
st.markdown("- 목록 2")
st.divider()

# markdown을 이용해서 HTML 직접 사용
# unsafe_allow_html=True 속성 설정 필수
st.markdown("""
    <h3>이것은 HTML 태그로 작성한 작은 제목</h3>
    <ul>
        <li>태극기</li>
        <li>애국가</li>
    </ul>
""", unsafe_allow_html=True)
st.divider()

# 표 만들기
# 판다스를 이용해서 데이터셋 생성
import pandas as pd

data = pd.DataFrame({
    "모델": ["gpt-4.1-mini", "gpt-4.1"],
    "용도": ["실습","고급 분석"],
    "비고": ["빠름", "정확"]
})

print(data)
st.dataframe(data, use_container_width=True)

# 딕셔너리 포함 리스트를 바로 표로 변환
phone_book = [
    {"no":1, "name":"홍길동", "phne":"010-1111-1111"},
    {"no":2, "name":"김길동", "phne":"010-1111-1113"},
    {"no":3, "name":"박길동", "phne":"010-1111-1112"},
    {"no":4, "name":"이길동", "phne":"010-1111-1114"}
]
st.header("::: 전화 번호부 :::")
st.dataframe(phone_book)
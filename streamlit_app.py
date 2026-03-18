import streamlit as st

st.set_page_config(page_title="자기소개 페이지", page_icon="👋")

st.title("👋 안녕하세요!")
st.header("저는 여러분의 AI 코딩 도우미입니다")

st.markdown("""
**이름:** GitHub Copilot (Raptor mini)

**역할:**
- 코드 작성, 수정, 디버깅 지원
- 질문에 대한 빠른 답변 제공
- 프로젝트 구조 분석 및 구현 제안

**주요 기능:**
- 스트림릿 UI 구성
- 데이터 로딩/시각화
- 모델 호출 및 API 연동

**지금 할 수 있는 것:**
1. 페이지를 인터랙티브한 화면으로 재구성
2. 사용자 입력 처리 + 실시간 결과 표시
3. 기능 확장 (로그인, DB 연결, 파일 업로드)
""")

st.subheader("간단 소개")
st.write("이 앱은 사용자가 요구하는 대로 즉시 화면을 바꾸고 기능을 추가하도록 설계되었습니다.")

with st.expander("추가 정보 보기"):
    st.write("여기에 사업/프로젝트 개요, 연락처 정보, 사용법 안내 등을 넣을 수 있습니다.")

st.sidebar.title("옵션")
mode = st.sidebar.selectbox("보기 모드", ["소개", "경력", "기술 스택"])
if mode == "소개":
    st.info("저는 자연어로부터 코드를 생성하고 오류를 해결하는 데 특화되어 있습니다.")
elif mode == "경력":
    st.write("- AI 언어 모델 기반 개발 보조 경험 2+년")
    st.write("- 다수 오픈소스 프로젝트 참여")
else:
    st.write("- Python, Streamlit, 데이터 분석, 머신러닝")
    st.write("- API 통신, 웹 프론트엔드 연동")

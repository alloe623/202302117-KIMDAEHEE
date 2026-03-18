import streamlit as st

st.set_page_config(page_title="김대희 자기소개", page_icon="👨‍🎓")

st.title("🎉 자기소개")

st.markdown("""
- **이름:** 김대희
- **나이:** 23살
- **사는 곳:** 구월동
- **학과:** 수학교육과
- **좋아하는 것:** 게임
""")

st.subheader("소개 동기")
st.write("세부 내용을 필요에 따라 추가하거나, 다른 정보를 나타내는 위젯도 언제든지 확장할 수 있습니다.")

st.sidebar.title("개인정보 확인")
if st.sidebar.button("정보 확인"):
    st.success("안녕하세요 김대희님, 23살, 구월동, 수학교육과, 게임을 좋아하십니다!")

st.sidebar.write("앱을 활용해 다른 소개 항목도 추가할 수 있어요.")

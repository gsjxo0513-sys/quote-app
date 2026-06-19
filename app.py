import streamlit as st
from logic import get_quote

st.title("오늘의 명언 추천 앱")
st.write("버튼을 누르면 랜덤 명언을 추천해줍니다.")

if st.button("명언 가져오기"):
    quote, author = get_quote()

    if quote:
        st.subheader("오늘의 명언")
        st.write(f"“{quote}”")
        st.write(f"- {author}")
        st.info("오늘도 힘내세요!")
    else:
        st.error("명언을 가져오지 못했습니다.")
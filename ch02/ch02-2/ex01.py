import streamlit as st

st.title("Hello, streamlit world!")

st.header("이것은 헤더 내용입니다")

st.write("이것은 일반적인 내용입니다!")
st.write("이것은 일반적인 내용입니다!")

st.session_state["messages"] = []
st.session_state["messages"].append(("user", "Hello"))
st.session_state["messages"].append(("user", "world"))
st.session_state["messages"].append(("user", "apple"))
st.session_state["messages"].append(("user", "banana"))

for idx, content in enumerate(st.session_state["messages"]) :
    st.write(idx, content[0], content[1])
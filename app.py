import streamlit as st
from router import router_agent

st.set_page_config(page_title="Education Assistant", page_icon="🎓")

st.title("🎓 Education Assistant Agent")
st.write("Ask about marks, explanations, or assignments")

user_input = st.text_input("Enter your question:")

if st.button("Submit"):
    if user_input.strip() == "":
        st.warning("Please enter a question")
    else:
        response = router_agent(user_input)
        st.success(response)

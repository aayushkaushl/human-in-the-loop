# frontend.py
import streamlit as st
import requests

API_URL = "http://127.0.0.1:5000"

st.title(" Humaan in loop agent")

query = st.text_input("Enter your query:", key="query_input")

for key in ["draft", "feedback_given", "final_answer"]:
    if key not in st.session_state:
        st.session_state[key] = None if key != "feedback_given" else False

# Step 1 - Generate Draft
if query and not st.session_state["draft"] and not st.session_state["feedback_given"]:
    try:
        res = requests.post(f"{API_URL}/generate_draft", json={"query": query})
        data = res.json()
        st.session_state["draft"] = data["draft_answer"]
    except Exception as e:
        st.error(f" Error generating draft: {str(e)}")

# Step 2 - Human Review
if st.session_state["draft"] and not st.session_state["feedback_given"]:
    st.subheader("🔎 Agent Draft Answer")
    st.write(st.session_state["draft"])

    edited = st.text_area(" Edit here:", st.session_state["draft"])
    if st.button("Approve / Submit"):
        try:
            st.session_state["feedback_given"] = True
            res = requests.post(f"{API_URL}/finalize", json={
                "query": query,
                "draft_answer": st.session_state["draft"],
                "human_feedback": edited
            })
            data = res.json()
            st.session_state["final_answer"] = data["final_answer"]

        except Exception as e:
            st.error(f"Error finalizing answer: {str(e)}")

# Step 3 - Final Answer + Reset
if st.session_state["final_answer"]:
    st.subheader(" Final Answer")
    st.success(st.session_state["final_answer"])

    if st.button(" Reset"):
        st.session_state.clear()
        st.session_state["query_input"] = ""
        st.rerun()


import streamlit as st

st.set_page_config(
    page_title="SKILLBRIDGE AI",
    page_icon="🌉",
    layout="wide"
)

st.title("🌉 SKILLBRIDGE AI")
st.subheader("AI-Powered Talent Matching Platform")

st.write("Connect company requirements with candidate skills.")

st.divider()

st.header("🎯 Talent Matcher")

required = st.text_input(
    "Company Required Skills",
    placeholder="Python, AI, SQL"
)

candidate = st.text_input(
    "Candidate Skills",
    placeholder="Python, HTML"
)

if st.button("Analyze Candidate"):
    req = [x.strip().lower() for x in required.split(",") if x.strip()]
    cand = [x.strip().lower() for x in candidate.split(",") if x.strip()]

    if not req or not cand:
        st.warning("Please enter both skill lists.")
    else:
        matched = [x for x in req if x in cand]
        missing = [x for x in req if x not in cand]
        score = round(len(matched) / len(req) * 100)

        st.metric("Skill Match", f"{score}%")
        st.success("Matched Skills: " + (", ".join(matched) or "None"))
        st.error("Missing Skills: " + (", ".join(missing) or "None"))

st.divider()
st.caption("SKILLBRIDGE AI | Talent Matching Prototype")

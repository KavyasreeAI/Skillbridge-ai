
import streamlit as st

st.set_page_config(
    page_title="SKILLBRIDGE AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 SKILLBRIDGE AI")
st.subheader("Intelligent Talent Matching Platform")
st.write("Connect skills with the right opportunities.")

menu = st.sidebar.selectbox(
    "Choose Module",
    [
        "AI Talent Matcher",
        "Skill Gap Analyzer",
        "Candidate Evaluation",
        "Job Role Matcher",
        "Company Dashboard",
        "AI Career Assistant"
    ]
)

elif menu == "AI Career Assistant":
    st.header("🤖 AI Career Assistant")
    st.write("Get AI-powered career guidance based on your skills.")

    skills = st.text_area("Enter your skills", "Python, AI, SQL")
    goal = st.text_input("Your career goal", "AI Engineer")

    if st.button("Generate Career Advice"):
        try:
            from huggingface_hub import InferenceClient

            client = InferenceClient(
                model="HuggingFaceH4/zephyr-7b-beta",
                token=st.secrets["HF_TOKEN"]
            )

            with st.spinner("AI is thinking..."):
                response = client.chat_completion(
                    messages=[
                        {
                            "role": "user",
                            "content": (
                                f"Act as a career mentor. Candidate skills: {skills}. "
                                f"Career goal: {goal}. Give a practical skill-gap "
                                "analysis and a short learning roadmap."
                            )
                        }
                    ],
                    max_tokens=400
                )

            st.subheader("Career Guidance")
            st.write(response.choices[0].message.content)

        except Exception as e:
            st.error(f"AI connection issue: {e}")


if menu == "AI Talent Matcher":
    st.header("🎯 AI Talent Matcher")
    skills = st.text_input("Enter your skills", "Python, AI")
    required = st.text_input("Required company skills", "Python, AI, SQL")

    if st.button("Find Match"):
        candidate = {s.strip().lower() for s in skills.split(",") if s.strip()}
        needs = {s.strip().lower() for s in required.split(",") if s.strip()}
        score = len(candidate & needs) / len(needs) * 100 if needs else 0
        st.metric("Skill Match", f"{score:.0f}%")
        st.write("Matched:", ", ".join(sorted(candidate & needs)) or "None")
        st.write("Missing:", ", ".join(sorted(needs - candidate)) or "None")

elif menu == "Skill Gap Analyzer":
    st.header("📊 Skill Gap Analyzer")
    required = st.text_input("Required Skills", "Python, AI, SQL")
    candidate = st.text_input("Candidate Skills", "Python, HTML")

    if st.button("Analyze Skill Gap"):
        r = {s.strip().lower() for s in required.split(",") if s.strip()}
        c = {s.strip().lower() for s in candidate.split(",") if s.strip()}
        score = len(r & c) / len(r) * 100 if r else 0
        st.metric("Skill Coverage", f"{score:.0f}%")
        st.success("Matched: " + (", ".join(sorted(r & c)) or "None"))
        st.warning("Skills to learn: " + (", ".join(sorted(r - c)) or "None"))

elif menu == "Candidate Evaluation":
    st.header("🧑‍💼 Candidate Evaluation")
    name = st.text_input("Candidate Name")
    skill_score = st.slider("Skills Score", 0, 100, 80)
    experience_score = st.slider("Experience Score", 0, 100, 70)

    if st.button("Evaluate Candidate"):
        score = skill_score * 0.7 + experience_score * 0.3
        st.metric("Demo Evaluation Score", f"{score:.1f}/100")
        st.write("Candidate:", name or "Unnamed")
        st.info("This is a demo score, not a validated hiring decision.")

elif menu == "Job Role Matcher":
    st.header("💼 Job Role Matcher")
    skills = st.text_input("Enter Candidate Skills", "Python, AI")
    jobs = {
        "AI Engineer": {"python", "ai"},
        "Data Analyst": {"sql", "python", "data analysis"},
        "Machine Learning Engineer": {"python", "machine learning", "deep learning"},
        "Python Developer": {"python", "django", "flask"},
        "Data Scientist": {"python", "statistics", "data science"}
    }

    if st.button("Find Suitable Jobs"):
        candidate = {s.strip().lower() for s in skills.split(",") if s.strip()}
        results = []
        for role, required in jobs.items():
            score = len(candidate & required) / len(required) * 100
            results.append((role, score))
        for role, score in sorted(results, key=lambda x: x[1], reverse=True):
            st.write(f"**{role}** — {score:.0f}% match")
            st.progress(int(score))

elif menu == "Company Dashboard":
    st.header("🏢 Company Dashboard")
    col1, col2, col3 = st.columns(3)
    col1.metric("Demo Candidates", "12")
    col2.metric("Skills Tracked", "18")
    col3.metric("Job Roles", "5")
    st.caption("Illustrative demo figures — not live company data.")
    st.info("Candidate records and company accounts are not connected yet.")


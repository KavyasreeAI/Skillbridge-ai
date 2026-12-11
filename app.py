
import streamlit as st

st.set_page_config(
    page_title="SKILLBRIDGE AI",
    page_icon="🚀",
    layout="wide"
)

def parse_skills(value):
    return {
        item.strip().lower()
        for item in value.split(",")
        if item.strip()
    }

st.title("🚀 SKILLBRIDGE AI")
st.subheader("Intelligent Talent Matching Platform")
st.write("Connecting talent, skills and opportunities.")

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

# 1. AI TALENT MATCHER
if menu == "AI Talent Matcher":
    st.header("🎯 AI Talent Matcher")

    skills = st.text_input("Candidate Skills", "Python, AI")
    required = st.text_input("Required Company Skills", "Python, AI, SQL")

    if st.button("Find Match"):
        candidate = parse_skills(skills)
        needs = parse_skills(required)

        if not needs:
            st.warning("Enter company requirements.")
        else:
            matched = candidate & needs
            missing = needs - candidate
            score = len(matched) / len(needs) * 100

            st.metric("Skill Match", f"{score:.0f}%")
            st.write("Matched Skills:", ", ".join(sorted(matched)) or "None")
            st.write("Missing Skills:", ", ".join(sorted(missing)) or "None")

# 2. SKILL GAP ANALYZER
elif menu == "Skill Gap Analyzer":
    st.header("📊 Skill Gap Analyzer")

    required = st.text_input("Required Skills", "Python, AI, SQL")
    candidate = st.text_input("Candidate Skills", "Python, HTML")

    if st.button("Analyze Skill Gap"):
        r = parse_skills(required)
        c = parse_skills(candidate)

        if not r:
            st.warning("Enter required skills.")
        else:
            matched = r & c
            missing = r - c
            score = len(matched) / len(r) * 100

            st.metric("Skill Coverage", f"{score:.0f}%")
            st.success("Matched: " + (", ".join(sorted(matched)) or "None"))
            st.warning("Skills to Learn: " + (", ".join(sorted(missing)) or "None"))

# 3. CANDIDATE EVALUATION
elif menu == "Candidate Evaluation":
    st.header("🧑‍💼 Candidate Evaluation")

    name = st.text_input("Candidate Name")
    skill_score = st.slider("Skills Score", 0, 100, 80)
    experience_score = st.slider("Experience Score", 0, 100, 70)

    if st.button("Evaluate Candidate"):
        score = skill_score * 0.7 + experience_score * 0.3

        st.metric("Demo Evaluation Score", f"{score:.1f}/100")
        st.write("Candidate:", name or "Unnamed")
        st.info("Demo score only. This is not a validated hiring decision.")

# 4. JOB ROLE MATCHER
elif menu == "Job Role Matcher":
    st.header("💼 Job Role Matcher")

    skills = st.text_input("Candidate Skills", "Python, AI, SQL")

    jobs = {
        "AI Engineer": {"python", "ai"},
        "Data Analyst": {"sql", "python", "data analysis"},
        "Machine Learning Engineer": {
            "python", "machine learning", "deep learning"
        },
        "Python Developer": {"python", "django", "flask"},
        "Data Scientist": {"python", "statistics", "data science"}
    }

    if st.button("Find Suitable Jobs"):
        candidate = parse_skills(skills)

        if not candidate:
            st.warning("Enter candidate skills.")
        else:
            results = []

            for role, required in jobs.items():
                score = len(candidate & required) / len(required) * 100
                results.append((role, score))

            for role, score in sorted(
                results, key=lambda item: item[1], reverse=True
            ):
                st.write(f"**{role}** — {score:.0f}% match")
                st.progress(int(score))

# 5. COMPANY DASHBOARD
elif menu == "Company Dashboard":
    st.header("🏢 Company Dashboard")
    st.caption("Illustrative demo data")

    col1, col2, col3 = st.columns(3)
    col1.metric("Demo Candidates", "12")
    col2.metric("Skills Tracked", "18")
    col3.metric("Job Roles", "5")

    st.info(
        "These are sample figures. No live company database "
        "or candidate records are connected yet."
    )

# 6. AI CAREER ASSISTANT
elif menu == "AI Career Assistant":
    st.header("🤖 AI Career Assistant")
    st.write("Get career guidance using a Hugging Face language model.")

    skills = st.text_area(
        "Enter Your Skills",
        "Python, AI, SQL"
    )

    goal = st.text_input(
        "Your Career Goal",
        "AI Engineer"
    )

    if st.button("Generate Career Advice"):
        token = st.secrets.get("HF_TOKEN", "")

        if not token:
            st.error("HF_TOKEN is missing. Add it in Streamlit Secrets.")
        elif not skills.strip() or not goal.strip():
            st.warning("Enter your skills and career goal.")
        else:
            try:
                from huggingface_hub import InferenceClient

                client = InferenceClient(token=token)

                with st.spinner("AI is generating career guidance..."):
                    response = client.chat_completion(
                        model="Qwen/Qwen2.5-7B-Instruct",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are a helpful career guidance assistant. "
                                    "Give practical, realistic and concise advice."
                                )
                            },
                            {
                                "role": "user",
                                "content": (
                                    f"My skills are: {skills}. "
                                    f"My career goal is: {goal}. "
                                    "Identify my skill gaps and provide a "
                                    "step-by-step learning roadmap."
                                )
                            }
                        ],
                        max_tokens=500
                    )

                st.subheader("Your AI Career Guidance")
                st.write(response.choices[0].message.content)

            except Exception as error:
                st.error(f"AI request failed: {error}")
                st.caption(
                    "Check your Hugging Face token, model availability "
                    "and inference access."
                )


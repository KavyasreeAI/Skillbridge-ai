
import streamlit as st

st.set_page_config(
    page_title="SKILLBRIDGE AI",
    page_icon="🚀",
    layout="wide"
)

def parse_skills(value):
    return {x.strip().lower() for x in value.split(",") if x.strip()}

st.title("🚀 SKILLBRIDGE AI")
st.caption("Intelligent Talent Matching Platform")
st.write("Connecting skills, candidates and opportunities.")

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

# 1. TALENT MATCHER
if menu == "AI Talent Matcher":
    st.header("🎯 AI Talent Matcher")
    candidate = st.text_input("Candidate Skills", "Python, AI")
    required = st.text_input("Company Required Skills", "Python, AI, SQL")

    if st.button("Find Match"):
        c, r = parse_skills(candidate), parse_skills(required)
        if not r:
            st.warning("Enter required skills.")
        else:
            matched = c & r
            missing = r - c
            st.metric("Skill Match", f"{len(matched)/len(r)*100:.0f}%")
            st.success("Matched: " + (", ".join(sorted(matched)) or "None"))
            st.warning("Missing: " + (", ".join(sorted(missing)) or "None"))

# 2. SKILL GAP
elif menu == "Skill Gap Analyzer":
    st.header("📊 Skill Gap Analyzer")
    required = st.text_input("Required Skills", "Python, AI, SQL")
    candidate = st.text_input("Candidate Skills", "Python, HTML")

    if st.button("Analyze Skill Gap"):
        r, c = parse_skills(required), parse_skills(candidate)
        if not r:
            st.warning("Enter required skills.")
        else:
            matched, missing = r & c, r - c
            st.metric("Skill Coverage", f"{len(matched)/len(r)*100:.0f}%")
            st.success("Matched: " + (", ".join(sorted(matched)) or "None"))
            st.warning("Learn: " + (", ".join(sorted(missing)) or "None"))

# 3. CANDIDATE EVALUATION
elif menu == "Candidate Evaluation":
    st.header("🧑‍💼 Candidate Evaluation")
    name = st.text_input("Candidate Name")
    skills = st.slider("Skills Score", 0, 100, 80)
    experience = st.slider("Experience Score", 0, 100, 70)

    if st.button("Evaluate Candidate"):
        score = skills * 0.7 + experience * 0.3
        st.metric("Demo Evaluation Score", f"{score:.1f}/100")
        st.write("Candidate:", name or "Unnamed")
        st.info("Demo score only. Not a validated hiring decision.")

# 4. JOB ROLE MATCHER
elif menu == "Job Role Matcher":
    st.header("💼 Job Role Matcher")
    skills = st.text_input("Your Skills", "Python, AI, SQL")

    jobs = {
        "AI Engineer": {"python", "ai"},
        "Data Analyst": {"sql", "python", "data analysis"},
        "Machine Learning Engineer": {"python", "machine learning", "deep learning"},
        "Python Developer": {"python", "django", "flask"},
        "Data Scientist": {"python", "statistics", "data science"}
    }

    if st.button("Find Suitable Jobs"):
        candidate = parse_skills(skills)
        if not candidate:
            st.warning("Enter your skills.")
        else:
            for role, required in sorted(
                jobs.items(),
                key=lambda item: len(candidate & item[1]) / len(item[1]),
                reverse=True
            ):
                score = len(candidate & required) / len(required) * 100
                st.write(f"**{role}** — {score:.0f}% match")
                st.progress(int(score))

# 5. COMPANY DASHBOARD
elif menu == "Company Dashboard":
    st.header("🏢 Company Dashboard")
    st.caption("Illustrative demo data")
    a, b, c = st.columns(3)
    a.metric("Demo Candidates", "12")
    b.metric("Skills Tracked", "18")
    c.metric("Job Roles", "5")
    st.info("Sample figures only. No live company database is connected.")

# 6. CAREER ASSISTANT
elif menu == "AI Career Assistant":
    st.header("🤖 AI Career Assistant")
    st.write("Get career guidance based on your skills and career goal.")

    skills = st.text_input("Your Skills", "Python, AI, SQL")
    goal = st.selectbox(
        "Choose Career Goal",
        ["AI Engineer", "Data Analyst", "Machine Learning Engineer",
         "Python Developer", "Data Scientist"]
    )

    roadmaps = {
        "AI Engineer": [
            "Strengthen Python programming",
            "Learn machine learning fundamentals",
            "Practice model building with scikit-learn",
            "Build and deploy an AI project"
        ],
        "Data Analyst": [
            "Learn SQL queries",
            "Improve Excel skills",
            "Practice Python and Pandas",
            "Build Power BI dashboards"
        ],
        "Machine Learning Engineer": [
            "Master Python and data processing",
            "Learn supervised and unsupervised learning",
            "Study model evaluation",
            "Build and deploy ML projects"
        ],
        "Python Developer": [
            "Strengthen Python fundamentals",
            "Learn APIs and backend development",
            "Practice Django or Flask",
            "Build and deploy web applications"
        ],
        "Data Scientist": [
            "Learn statistics and probability",
            "Practice Python and Pandas",
            "Study machine learning",
            "Complete real-world data projects"
        ]
    }

    if st.button("Generate Career Advice"):
        if not skills.strip():
            st.warning("Please enter your skills.")
        else:
            st.subheader("Your Career Roadmap")
            st.write("**Current skills:**", skills)
            st.write("**Career goal:**", goal)

            st.write("**Recommended learning steps:**")
            for i, step in enumerate(roadmaps[goal], 1):
                st.write(f"{i}. {step}")

            st.success("Start with one step and build a practical project.")
            st.caption(
                "This is rule-based career guidance, not a live AI model response."
            )

st.sidebar.divider()
st.sidebar.caption("SKILLBRIDGE AI | Prototype")

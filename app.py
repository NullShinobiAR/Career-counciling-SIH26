import streamlit as st

st.set_page_config(
    page_title="AI Career Counselling",
    page_icon="🎓",
    layout="wide",
)

st.title("🎓 AI-Enabled Career Counselling")
st.subheader("Family Decision-Support Platform for Vocational Education")
st.write(
    "Explore vocational career pathways based on a student's interests, "
    "education, current skills, training budget, and preferences."
)

CAREERS = [
    {
        "career": "Electronics Technician",
        "interest": ["Electronics", "Technology"],
        "education": ["10th", "12th", "Diploma"],
        "skills": ["Electronics", "Electrical"],
        "budget": ["Low", "Medium"],
        "course": "Diploma / ITI in Electronics",
        "jobs": "Electronics Technician, Service Technician",
        "reason": "Suitable for students interested in electronics and practical technical work.",
        "required_skills": ["Basic Electronics", "Digital Electronics", "Circuit Testing"],
    },
    {
        "career": "Embedded Systems Technician",
        "interest": ["Electronics", "Technology", "Programming"],
        "education": ["12th", "Diploma", "Degree"],
        "skills": ["Electronics", "Programming"],
        "budget": ["Medium", "High"],
        "course": "Embedded Systems / IoT Training",
        "jobs": "Embedded Technician, IoT Technician",
        "reason": "Good pathway for students interested in electronics combined with programming.",
        "required_skills": ["C Programming", "Microcontrollers", "Arduino", "IoT"],
    },
    {
        "career": "Industrial Automation Technician",
        "interest": ["Electronics", "Technology", "Machines"],
        "education": ["10th", "12th", "Diploma"],
        "skills": ["Electrical", "Electronics", "Machines"],
        "budget": ["Medium", "High"],
        "course": "PLC / Industrial Automation",
        "jobs": "Automation Technician, PLC Technician",
        "reason": "Suitable for students interested in machines, control systems and industrial technology.",
        "required_skills": ["PLC", "Sensors", "Industrial Control"],
    },
    {
        "career": "Web Developer",
        "interest": ["Programming", "Technology"],
        "education": ["12th", "Diploma", "Degree"],
        "skills": ["Programming"],
        "budget": ["Low", "Medium"],
        "course": "Web Development / Software Training",
        "jobs": "Web Developer, Front-End Developer",
        "reason": "Suitable for students interested in computers, programming and website development.",
        "required_skills": ["HTML", "CSS", "JavaScript", "Programming"],
    },
    {
        "career": "Electrical Technician",
        "interest": ["Electrical", "Machines"],
        "education": ["10th", "12th", "Diploma"],
        "skills": ["Electrical"],
        "budget": ["Low", "Medium"],
        "course": "ITI Electrical / Diploma Electrical",
        "jobs": "Electrical Technician, Maintenance Technician",
        "reason": "Suitable for students interested in electrical systems and hands-on technical work.",
        "required_skills": ["Electrical Wiring", "Circuit Testing", "Electrical Safety"],
    },
    {
        "career": "Automobile Technician",
        "interest": ["Automobile", "Machines"],
        "education": ["10th", "12th", "Diploma"],
        "skills": ["Mechanical", "Machines"],
        "budget": ["Low", "Medium"],
        "course": "ITI Automobile / Automobile Diploma",
        "jobs": "Automobile Technician, Service Technician",
        "reason": "Good choice for students interested in vehicles, machines and practical work.",
        "required_skills": ["Vehicle Maintenance", "Engine Basics", "Diagnostics"],
    },
    {
        "career": "Healthcare Technician",
        "interest": ["Healthcare", "Science"],
        "education": ["12th", "Diploma"],
        "skills": ["Science"],
        "budget": ["Medium", "High"],
        "course": "Medical Laboratory / Healthcare Technician Training",
        "jobs": "Lab Technician, Healthcare Assistant",
        "reason": "Suitable for students interested in healthcare and science-related practical work.",
        "required_skills": ["Basic Healthcare", "Laboratory Skills", "Medical Safety"],
    },
]


def recommend_careers(education, interest, skill, budget, location):
    """Score career pathways using the profile criteria defined in this demo."""
    results = []

    for career in CAREERS:
        score = 0
        reasons = []

        if interest in career["interest"]:
            score += 40
            reasons.append("Matches your interest")

        if education in career["education"]:
            score += 20
            reasons.append("Matches your education level")

        if skill in career["skills"]:
            score += 20
            reasons.append("Matches your current skill")

        if budget in career["budget"]:
            score += 10
            reasons.append("Fits your training budget")

        # Location is collected for future location-aware course/provider matching.
        # It is deliberately not scored until verified location/course data is added.

        results.append(
            {
                "Career": career["career"],
                "Score": score,
                "Course": career["course"],
                "Jobs": career["jobs"],
                "Reason": career["reason"],
                "Match Details": ", ".join(reasons) if reasons else "No direct profile match",
                "Required Skills": career["required_skills"],
            }
        )

    return sorted(results, key=lambda item: item["Score"], reverse=True)


with st.sidebar:
    st.header("👤 Student Profile")
    name = st.text_input("Student Name")
    education = st.selectbox("Education Level", ["10th", "12th", "Diploma", "Degree"])
    interest = st.selectbox(
        "Main Interest",
        ["Electronics", "Technology", "Programming", "Electrical", "Machines",
         "Automobile", "Healthcare", "Science"],
    )
    skill = st.selectbox(
        "Current Skill",
        ["Electronics", "Programming", "Electrical", "Mechanical", "Machines", "Science"],
    )
    budget = st.selectbox("Training Budget", ["Low", "Medium", "High"])
    location = st.text_input("Preferred Location", "Tamil Nadu")
    parent_concern = st.selectbox(
        "Main Family Concern",
        ["Job Opportunities", "Course Cost", "Course Duration", "Career Stability", "Future Growth"],
    )
    find_path = st.button("🔍 Find My Career Path", use_container_width=True)

if find_path:
    results = recommend_careers(education, interest, skill, budget, location)
    student_name = name.strip() or "Student"

    st.success(f"Hello {student_name}! Here are your suggested career pathways.")
    st.caption(
        "The match score is a rule-based profile match, not an employment probability "
        "or a prediction of admission or salary."
    )

    st.header("🎯 Recommended Career Pathways")
    for index, result in enumerate(results[:3], start=1):
        st.subheader(f"{index}. {result['Career']} — {result['Score']}% profile match")
        col1, col2 = st.columns(2)

        with col1:
            st.write("**Recommended course**")
            st.write(result["Course"])
            st.write("**Possible jobs**")
            st.write(result["Jobs"])

        with col2:
            st.write("**Why this pathway?**")
            st.write(result["Reason"])
            st.write("**Matching factors**")
            st.write(result["Match Details"])

        st.divider()

    st.header("📊 Skill Gap Analysis")
    top_career = next(item for item in CAREERS if item["career"] == results[0]["Career"])
    st.write(f"Skills to develop for **{top_career['career']}**:")
    for required in top_career["required_skills"]:
        st.warning(f"📚 Learn or strengthen: {required}")

    st.header("👨‍👩‍👧 Family Decision Support")
    st.write(f"Your main family concern is **{parent_concern}**.")
    family_guidance = {
        "Job Opportunities": (
            "Compare local vacancies, employer requirements, placement records, "
            "and opportunities for practical training."
        ),
        "Course Cost": (
            "Compare total fees, tools, travel, accommodation, scholarships, "
            "and government ITI or skill-development options."
        ),
        "Course Duration": (
            "Check the official duration, attendance requirements, practical hours, "
            "and any apprenticeship period before enrolling."
        ),
        "Career Stability": (
            "Compare industry demand, transferable skills, safety requirements, "
            "and opportunities for further training."
        ),
        "Future Growth": (
            "Choose a pathway that supports continuous learning, recognized "
            "certifications, and progression to higher-level roles."
        ),
    }
    st.info(family_guidance[parent_concern])

    st.header("💡 Recommendation Explanation")
    st.write(
        f"Based on the student's **{interest}** interest, **{education}** education, "
        f"current skill in **{skill}**, and **{budget}** training budget, "
        f"the highest-scoring pathway in this demo is **{results[0]['Career']}**."
    )
    if location.strip():
        st.caption(f"Preferred location recorded: {location.strip()}")

    st.warning(
        "This is an educational decision-support demo. It does not use a trained AI/ML "
        "model or live course, job-market, salary, or admission data. Verify course "
        "recognition, fees, eligibility, and employment information with official sources "
        "and qualified counsellors."
    )
else:
    st.info("Enter the student's profile in the sidebar, then select **Find My Career Path**.")

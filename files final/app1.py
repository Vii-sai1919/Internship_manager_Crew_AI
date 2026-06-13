
import streamlit as st
import tempfile
import os
from dotenv import load_dotenv

from crew import build_crew

load_dotenv()

st.set_page_config(
    page_title="AI Internship Hunter",
    page_icon="🚀",
    layout="wide"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>
.main {
    padding-top: 1rem;
}

.hero {
    text-align: center;
    padding: 2rem;
    border-radius: 20px;
    background: linear-gradient(135deg,#0f172a,#1e293b);
    color:white;
    margin-bottom:2rem;
}

.metric-card {
    padding:1rem;
    border-radius:15px;
    background:#111827;
    color:white;
}

.stButton > button {
    width:100%;
    height:3rem;
    font-size:18px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# ==========================================================
# HEADER
# ==========================================================

st.markdown("""
<div class="hero">
    <h1>🚀 AI Internship Hunter</h1>
    <h4>CrewAI Powered Internship Discovery & Cold Outreach System</h4>
</div>
""", unsafe_allow_html=True)

# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.title("⚙️ Preferences")

domain = st.sidebar.text_input(
    "Target Domain",
    placeholder="Software Engineering, AI/ML, Finance..."
)

location = st.sidebar.text_input(
    "Location",
    placeholder="Remote, Mumbai, Bangalore..."
)

role_type = st.sidebar.selectbox(
    "Role Type",
    [
        "Internship",
        "Summer Internship",
        "Research Internship",
        "Off-Campus Internship",
        "Full Time"
    ]
)

uploaded_cv = st.sidebar.file_uploader(
    "Upload CV",
    type=["pdf"]
    )
if uploaded_cv:
    st.sidebar.success(f"✅ CV loaded: {uploaded_cv.name}")


# ==========================================================
# MAIN INPUT SUMMARY
# ==========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🎯 Domain", domain if domain else "-")

with col2:
    st.metric("📍 Location", location if location else "-")

with col3:
    st.metric("💼 Role", role_type)

st.divider()

# ==========================================================
# RUN BUTTON
# ==========================================================

run_search = st.button("🔍 Find Opportunities")

# ==========================================================
# PIPELINE EXECUTION
# ==========================================================

if run_search:

    if not domain:
        st.error("Please enter a target domain.")
        st.stop()

    if uploaded_cv is None:
        st.error("Please upload your CV.")
        st.stop()

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_cv.read())
        cv_path = tmp.name

    user_inputs = {
        "domain": domain,
        "location": location,
        "role_type": role_type,
        "cv_path": cv_path
    }

    progress = st.progress(0)

    status = st.empty()

    try:

        status.info("Agent 1/7 → Searching internships...")
        progress.progress(15)

        crew = build_crew()

        status.info("Running AI pipeline...")
        progress.progress(35)

        result = crew.kickoff(inputs=user_inputs)

        progress.progress(100)
        status.success("Pipeline Complete ✅")

        st.balloons()

        st.divider()

        st.subheader("📋 Final Report")

        st.markdown(str(result))

        st.download_button(
            label="⬇️ Download Report",
            data=str(result),
            file_name="internship_report.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"Error: {str(e)}")

# ==========================================================
# INFO SECTION
# ==========================================================

with st.expander("🤖 What does this system do?"):

    st.markdown("""
### AI Agent Workflow

1. 🔍 Internship Search Agent
   - Finds internships from multiple sources

2. 🏢 Company Research Agent
   - Studies each company

3. 📄 CV Fit Scoring Agent
   - Matches opportunities against your resume

4. 🎯 Opportunity Filter Agent
   - Removes weak matches

5. 🤝 Outreach Decision Agent
   - Decides where cold outreach is worthwhile

6. ✉️ Cold Email Agent
   - Generates personalized outreach emails

7. 📊 Report Agent
   - Creates final ranked report
""")
    

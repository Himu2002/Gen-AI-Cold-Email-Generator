import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import streamlit as st
from langchain_community.document_loaders import WebBaseLoader

from app.projects import Projects
from app.chains import Chain
from app.utils import clean_text


def create_streamlit_app(chain, projects, clean_text):
    st.title("📧 Cold Mail Generator")

    url_input = st.text_input(
        "Enter a Job URL:",
        value="https://careers.nike.com/software-engineer-iii-backend-itc/job/R-76246"
    )

    submit_button = st.button("Generate Email")

    if submit_button:
        if not url_input:
            st.warning("Please enter a URL")
            return

        try:
            with st.spinner("🔍 Scraping job page..."):
                loader = WebBaseLoader([url_input])
                raw_data = loader.load()

                if not raw_data:
                    st.error("Failed to load page content")
                    return

                data = clean_text(raw_data.pop().page_content)

            with st.spinner("🧠 Extracting job details..."):
                jobs = chain.extract_jobs(data)

            # ✅ Use projects (not portfolio)
            projects.load_projects()

            for job in jobs:
                skills = job.get('skills', [])

                links = projects.query_links(skills)
                links = ", ".join(links) if links else ""

                with st.spinner("✍️ Generating email..."):
                    email = chain.write_mail(job, links)

                st.subheader("📨 Generated Email")
                st.code(email, language='markdown')

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")


# ✅ Cache Projects
@st.cache_resource
def load_projects():
    p = Projects()
    p.load_projects()
    return p


if __name__ == "__main__":
    st.set_page_config(
        layout="wide",
        page_title="Cold Email Generator",
        page_icon="📧"
    )

    chain = Chain()
    projects = load_projects()

    create_streamlit_app(chain, projects, clean_text)
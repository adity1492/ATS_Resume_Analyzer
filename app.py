import streamlit as st
import json

if "pdf_file" not in st.session_state:
    st.session_state.pdf_file = None

if "docx_file" not in st.session_state:
    st.session_state.docx_file = None

if "resume_data" not in st.session_state:
    st.session_state.resume_data = None

if "optimized_resume" not in st.session_state:
    st.session_state.optimized_resume = ""

if "preview_image" not in st.session_state:
    st.session_state.preview_image = None  
if (
    st.session_state.preview_image
    and not isinstance(
        st.session_state.preview_image,
        str
    )
):
    st.session_state.preview_image = None 

if "photo_path" not in st.session_state:
    st.session_state.photo_path = None

from resume_parser_ai import (
    extract_resume_data
)
from canva_docx_builder import (
    create_canva_docx
)

from parser import extract_pdf_text
from ai_engine import (
    analyze_resume,
    compare_resume_jd,
    generate_optimized_resume
)


from pdf_builder import create_pdf_resume
from designer_resume import (
    create_designer_resume
)

from modern_resume_template import (
    create_modern_resume
)

from pdf_preview import (
    pdf_to_image
)

st.set_page_config(
    page_title="AI ATS Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.set_page_config(
    page_title="AI ATS Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

with st.sidebar:

    st.title("📄 ATS Resume Analyzer")

    st.markdown("---")

    st.success(
        "AI Powered Resume Builder"
    )

    st.markdown(
        """
        ### Features

        ✅ ATS Analysis

        ✅ Resume Optimization

        ✅ Resume Preview

        ✅ PDF Download

        ✅ DOCX Download
        """
    )

st.title(
    " AI Powered ATS Resume Analyzer"
)

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)
photo_file = st.file_uploader(
    "Upload Profile Photo",
    type=["jpg", "jpeg", "png"]
)
if photo_file:

    with open(
        "profile_photo.png",
        "wb"
    ) as f:

        f.write(
            photo_file.getbuffer()
        )

    st.session_state.photo_path = (
        "profile_photo.png"
    )

    st.success(
        "Photo Uploaded Successfully"
    )


if uploaded_file:

    resume_text = extract_pdf_text(
        uploaded_file
    )

    st.success("Resume Uploaded Successfully")

    st.subheader("Job Description")

    job_description = st.text_area(
        "Paste Job Description Here",
        height=250
    )

    # ===================================
    # ATS ANALYSIS
    # ===================================

    if st.button("ATS Analysis"):

        if not job_description.strip():

            st.error(
                "Please enter Job Description"
            )

        else:

            with st.spinner(
                "Analyzing Resume..."
            ):

                result = compare_resume_jd(
                    resume_text,
                    job_description
                )

            st.subheader("ATS Report")

            st.write(result)

    # ===================================
    # OPTIMIZED RESUME
    # ===================================

    if st.button(
        "Generate Optimized Resume"
    ):

        if not job_description.strip():

            st.error(
                "Please enter Job Description"
            )

        else:

            with st.spinner(
                "Generating Optimized Resume..."
            ):

                optimized_resume = (
                    generate_optimized_resume(
                        resume_text,
                        job_description
                    )
                )

                st.session_state[
                    "optimized_resume"
                ] = optimized_resume

                resume_json = extract_resume_data(
                    optimized_resume
                )
                import re

            match = re.search(
                r"```json\s*(\{.*?\})\s*```",
                resume_json,
                re.DOTALL
            )

            if match:

                resume_json = match.group(1)
                resume_data = json.loads(
                    resume_json
                )

                st.session_state[
                    "resume_data"
                ] = resume_data

            else:

                match = re.search(
                    r"(\{.*\})",
                    resume_json,
                    re.DOTALL
                )

                if match:

                    resume_json = match.group(1)

                else:

                    st.error(
                        "No valid JSON found."
                    )

                    st.stop()
            pdf_file = create_pdf_resume(
                optimized_resume
            )
            if st.session_state.resume_data:

                docx_file = create_canva_docx(
                    st.session_state.resume_data
                )

                st.session_state.docx_file = (
                    docx_file
                )
            if st.session_state.resume_data:

                docx_file = create_canva_docx(
                    st.session_state.resume_data
                )

                st.session_state.docx_file = (
                    docx_file
                )

            modern_pdf = None

            if st.session_state.resume_data:

                modern_pdf = create_modern_resume(
                    st.session_state.resume_data,
                    st.session_state.photo_path
                )

            if modern_pdf:

                preview_image = pdf_to_image(
                    modern_pdf
                )

                st.session_state.preview_image = (
                    preview_image
                )

                st.session_state.pdf_file = (
                    modern_pdf
                )
    # ===================================
    # RESUME EDITOR
    # ===================================

    if st.session_state.resume_data:

        st.subheader(
            "Resume Editor"
        )

        st.session_state.resume_data["name"] = st.text_input(
            "Name",
            st.session_state.resume_data.get(
                "name",
                ""
            )
        )

        st.session_state.resume_data["email"] = st.text_input(
            "Email",
            st.session_state.resume_data.get(
                "email",
                ""
            )
        )

        st.session_state.resume_data["phone"] = st.text_input(
            "Phone",
            st.session_state.resume_data.get(
                "phone",
                ""
            )
        )

        st.session_state.resume_data["summary"] = st.text_area(
            "Summary",
            st.session_state.resume_data.get(
                "summary",
                ""
            ),
            height=150
        )

        skills_text = st.text_area(
            "Skills (one per line)",
            "\n".join(
                st.session_state.resume_data.get(
                    "skills",
                    []
                )
            ),
            height=150
        )

        st.session_state.resume_data["skills"] = [
            skill.strip()
            for skill in skills_text.split("\n")
            if skill.strip()
        ]

        experience_text = st.text_area(
            "Experience (one per line)",
            "\n".join(
                st.session_state.resume_data.get(
                    "experience",
                    []
                )
            ),
            height=150
        )

        st.session_state.resume_data["experience"] = [
            item.strip()
            for item in experience_text.split("\n")
            if item.strip()
        ]
        education_text = st.text_area(
            "Education (one per line)",
            "\n".join(
                st.session_state.resume_data.get(
                    "education",
                    []
                )
            ),
            height=150
        )

        st.session_state.resume_data["education"] = [
            item.strip()
            for item in education_text.split("\n")
            if item.strip()
        ]
        projects_text = st.text_area(
            "Projects (one per line)",
            "\n".join(
                st.session_state.resume_data.get(
                    "projects",
                    []
                )
            ),
            height=150
        )

        st.session_state.resume_data["projects"] = [
            item.strip()
            for item in projects_text.split("\n")
            if item.strip()
        ]

        cert_text = st.text_area(
            "Certifications (one per line)",
            "\n".join(
                st.session_state.resume_data.get(
                    "certifications",
                    []
                )
            ),
            height=150
        )

        st.session_state.resume_data["certifications"] = [
            item.strip()
            for item in cert_text.split("\n")
            if item.strip()
        ]
    

        if st.button(
            "🔄 Update Preview"
        ):

            modern_pdf = create_modern_resume(
                st.session_state.resume_data,
                st.session_state.photo_path
            )

            if modern_pdf:

                preview_image = pdf_to_image(
                    modern_pdf
                )

                st.session_state.preview_image = (
                    preview_image
                )

            st.success(
                "Preview Updated Successfully"
            )

    # ===================================
    # RESUME PREVIEW
    # ===================================

    import os

    if (
        st.session_state.preview_image
        and os.path.exists(
            st.session_state.preview_image
        )
    ):

        st.subheader(
            "Resume Preview"
        )

        col1, col2 = st.columns([1, 2])

        with col2:

            st.image(
                st.session_state.preview_image,
                use_container_width=True
            )
    # ===================================
    # DOWNLOAD BUTTONS
    # ===================================

    if st.session_state.docx_file:

        with open(
            st.session_state.docx_file,
            "rb"
        ) as file:

            st.download_button(
                label="📥 Download DOCX Resume",
                data=file,
                file_name="ATS_Optimized_Resume.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                key="download_docx"
            )

    if st.session_state.pdf_file:

        with open(
            st.session_state.pdf_file,
            "rb"
        ) as file:

            st.download_button(
                label="📄 Download PDF Resume",
                data=file,
                file_name="ATS_Optimized_Resume.pdf",
                mime="application/pdf",
                key="download_pdf"
            )
            
    st.markdown("---")

st.caption(
    "Developed by Aditya Raj | AI Powered ATS Resume Analyzer"
)
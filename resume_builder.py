from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


def create_docx_resume(
    resume_content,
    output_file="optimized_resume.docx"
):

    doc = Document()

    # Name Header
    heading = doc.add_paragraph()

    heading.alignment = (
        WD_PARAGRAPH_ALIGNMENT.CENTER
    )

    title = heading.add_run(
        "ATS OPTIMIZED RESUME"
    )

    title.bold = True
    title.font.size = Pt(24)

    title.font.color.rgb = RGBColor(
        0,
        51,
        102
    )

    doc.add_paragraph()

    lines = resume_content.split("\n")

    section_keywords = [
        "SUMMARY",
        "SKILLS",
        "PROJECTS",
        "EXPERIENCE",
        "EDUCATION",
        "CERTIFICATIONS",
        "CONTACT"
    ]

    for line in lines:

        line = line.strip()

        if not line:
            continue

        clean_line = (
            line.replace("*", "")
            .replace("#", "")
        )

        is_heading = False

        for keyword in section_keywords:

            if keyword in clean_line.upper():

                is_heading = True
                break

        if is_heading:

            para = doc.add_paragraph()

            run = para.add_run(
                clean_line
            )

            run.bold = True

            run.font.size = Pt(16)

            run.font.color.rgb = RGBColor(
                0,
                51,
                102
            )

        else:

            para = doc.add_paragraph(
                clean_line
            )

            para.style = doc.styles[
                "Normal"
            ]

    doc.save(
        output_file
    )

    return output_file
from docx import Document
from docx.shared import Inches
from docx.shared import Pt
from docx.shared import RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


def create_canva_docx(
    resume_data,
    output_file="canva_resume.docx"
):
    if resume_data is None:
        return None

    doc = Document()

    # =========================
    # NAME
    # =========================

    title = doc.add_paragraph()

    title.alignment = (
        WD_PARAGRAPH_ALIGNMENT.CENTER
    )

    run = title.add_run(
        resume_data.get(
            "name",
            ""
        )
    )

    run.bold = True
    run.font.size = Pt(24)

    run.font.color.rgb = RGBColor(
        50,
        50,
        50
    )

    subtitle = doc.add_paragraph()

    subtitle.alignment = (
        WD_PARAGRAPH_ALIGNMENT.CENTER
    )

    subtitle.add_run(
        "Computer Science Engineer"
    )

    doc.add_paragraph()

    # =========================
    # CONTACT
    # =========================

    heading = doc.add_paragraph()

    run = heading.add_run(
        "CONTACT"
    )

    run.bold = True
    run.font.size = Pt(14)

    doc.add_paragraph(
        resume_data.get(
            "email",
            ""
        )
    )

    doc.add_paragraph(
        resume_data.get(
            "phone",
            ""
        )
    )

    doc.add_paragraph(
        resume_data.get(
            "linkedin",
            ""
        )
    )

    # =========================
    # SUMMARY
    # =========================

    heading = doc.add_paragraph()

    run = heading.add_run(
        "ABOUT ME"
    )

    run.bold = True
    run.font.size = Pt(14)

    doc.add_paragraph(
        resume_data.get(
            "summary",
            ""
        )
    )

    # =========================
    # SKILLS
    # =========================

    heading = doc.add_paragraph()

    run = heading.add_run(
        "SKILLS"
    )

    run.bold = True
    run.font.size = Pt(14)

    for skill in resume_data.get(
        "skills",
        []
    ):

        doc.add_paragraph(
            skill,
            style="List Bullet"
        )

    # =========================
    # EXPERIENCE
    # =========================

    heading = doc.add_paragraph()

    run = heading.add_run(
        "WORK EXPERIENCE"
    )

    run.bold = True
    run.font.size = Pt(14)

    for exp in resume_data.get(
        "experience",
        []
    ):

        doc.add_paragraph(
            exp,
            style="List Bullet"
        )

    # =========================
    # EDUCATION
    # =========================

    heading = doc.add_paragraph()

    run = heading.add_run(
        "EDUCATION"
    )

    run.bold = True
    run.font.size = Pt(14)

    for edu in resume_data.get(
        "education",
        []
    ):

        doc.add_paragraph(
            edu,
            style="List Bullet"
        )

    # =========================
    # PROJECTS
    # =========================

    heading = doc.add_paragraph()

    run = heading.add_run(
        "PROJECTS"
    )

    run.bold = True
    run.font.size = Pt(14)

    for project in resume_data.get(
        "projects",
        []
    ):

        doc.add_paragraph(
            project,
            style="List Bullet"
        )

    # =========================
    # CERTIFICATIONS
    # =========================

    heading = doc.add_paragraph()

    run = heading.add_run(
        "CERTIFICATIONS"
    )

    run.bold = True
    run.font.size = Pt(14)

    for cert in resume_data.get(
        "certifications",
        []
    ):

        doc.add_paragraph(
            cert,
            style="List Bullet"
        )

    doc.save(
        output_file
    )

    return output_file
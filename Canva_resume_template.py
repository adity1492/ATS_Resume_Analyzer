from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def create_canva_resume(
    resume_data,
    output_file="canva_resume.pdf"
):

    c = canvas.Canvas(
        output_file,
        pagesize=A4
    )

    width, height = A4

    # Left Pink Sidebar
    c.setFillColor(
        colors.HexColor("#E8DADA")
    )

    c.rect(
        0,
        0,
        180,
        height,
        fill=1
    )

    # Right White Area
    c.setFillColor(colors.white)

    c.rect(
        180,
        0,
        width - 180,
        height,
        fill=1
    )

    # Name
    c.setFillColor(colors.black)

    c.setFont(
        "Helvetica-Bold",
        28
    )

    c.drawString(
        220,
        height - 80,
        resume_data.get("name", "")
    )

    # About Me
    c.setFont(
        "Helvetica-Bold",
        14
    )

    c.drawString(
        20,
        height - 220,
        "ABOUT ME"
    )

    c.setFont(
        "Helvetica",
        10
    )

    summary = resume_data.get(
        "summary",
        ""
    )

    c.drawString(
        20,
        height - 240,
        summary[:120]
    )

    # Contact
    c.setFont(
        "Helvetica-Bold",
        14
    )

    c.drawString(
        20,
        height - 340,
        "CONTACT"
    )

    c.setFont(
        "Helvetica",
        10
    )

    c.drawString(
        20,
        height - 360,
        resume_data.get("email", "")
    )

    c.drawString(
        20,
        height - 380,
        resume_data.get("phone", "")
    )

    # Skills
    c.setFont(
        "Helvetica-Bold",
        14
    )

    c.drawString(
        20,
        height - 470,
        "SKILLS"
    )

    c.setFont(
        "Helvetica",
        10
    )

    y = height - 490

    for skill in resume_data.get(
        "skills",
        []
    ):

        c.drawString(
            20,
            y,
            f"• {skill}"
        )

        y -= 15

    # Experience
    c.setFont(
        "Helvetica-Bold",
        16
    )

    c.drawString(
        220,
        height - 180,
        "WORK EXPERIENCE"
    )

    # Education
    c.drawString(
        220,
        y - 20,
        "EDUCATION"
    )

    c.save()

    return output_file
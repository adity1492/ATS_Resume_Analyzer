from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def create_modern_blue_resume(
    resume_content,
    output_file="modern_blue_resume.pdf"
):

    c = canvas.Canvas(
        output_file,
        pagesize=A4
    )

    width, height = A4

    # ======================
    # Blue Header
    # ======================

    c.setFillColor(
        colors.HexColor("#1E3A8A")
    )

    c.rect(
        0,
        height - 120,
        width,
        120,
        fill=1
    )

    # ======================
    # Title
    # ======================

    c.setFillColor(colors.white)

    c.setFont(
        "Helvetica-Bold",
        28
    )

    c.drawCentredString(
        width / 2,
        height - 60,
        "PROFESSIONAL RESUME"
    )

    # ======================
    # Sidebar
    # ======================

    c.setFillColor(
        colors.HexColor("#E5E7EB")
    )

    c.rect(
        0,
        0,
        160,
        height - 120,
        fill=1
    )

    c.setFillColor(colors.black)

    c.setFont(
        "Helvetica-Bold",
        14
    )

    c.drawString(
        20,
        height - 160,
        "CONTACT"
    )

    c.drawString(
        20,
        height - 300,
        "SKILLS"
    )

    # ======================
    # Main Content
    # ======================

    c.setFont(
        "Helvetica",
        10
    )

    y = height - 160

    for line in resume_content.split("\n"):

        line = line.strip()

        if not line:
            continue

        if y < 50:

            c.showPage()

            y = height - 50

        c.drawString(
            180,
            y,
            line[:110]
        )

        y -= 15

    c.save()

    return output_file
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def create_designer_resume(
    resume_content,
    output_file="designer_resume.pdf"
):

    c = canvas.Canvas(
        output_file,
        pagesize=A4
    )

    width, height = A4

    # Blue Header
    c.setFillColor(colors.darkblue)
    c.rect(
        0,
        height - 120,
        width,
        120,
        fill=1
    )

    # Title
    c.setFillColor(colors.white)
    c.setFont(
        "Helvetica-Bold",
        24
    )

    c.drawString(
        50,
        height - 70,
        "ATS OPTIMIZED RESUME"
    )

    # Body
    c.setFillColor(colors.black)
    c.setFont(
        "Helvetica",
        10
    )

    y = height - 150

    for line in resume_content.split("\n"):

        line = line.strip()

        if line:

            c.drawString(
                50,
                y,
                line[:100]
            )

            y -= 15

            if y < 50:

                c.showPage()

                y = height - 50

    c.save()

    return output_file
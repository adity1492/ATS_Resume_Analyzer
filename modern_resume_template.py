from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
from reportlab.lib.utils import ImageReader



def draw_wrapped_text(
    c,
    text,
    x,
    y,
    max_chars=30
):

    words = str(text).split()

    line = ""

    for word in words:

        if len(line + word) < max_chars:

            line += word + " "

        else:

            c.drawString(
                x,
                y,
                line
            )

            y -= 12

            line = word + " "

    if line:

        c.drawString(
            x,
            y,
            line
        )

        y -= 12

    return y


def create_modern_resume(
    resume_data,
    photo_path=None,
    output_file="modern_resume.pdf"

):
    if resume_data is None:

        resume_data = {}

    c = canvas.Canvas(
        output_file,
        pagesize=A4
    )

    width, height = A4

    # Background
    c.setFillColor(colors.white)
    c.rect(0, 0, width, height, fill=1)

    # =========================
    # LEFT SIDEBAR
    # =========================

    c.setFillColor(
        colors.HexColor("#E8DADA")
    )

    c.rect(
        0,
        0,
        200,
        height,
        fill=1
    )

   # =========================
    # PROFILE PHOTO
    # =========================

    photo_x = 40
    photo_y = height - 190

    if photo_path:

        try:

            c.drawImage(
                photo_path,
                40,
                height - 220,
                width=120,
                height=120
            )

        except:

            c.rect(
                40,
                height - 220,
                120,
                120
            )
            c.drawString(
                photo_x + 30,
                photo_y + 60,
                "PHOTO"
            )

    else:

        c.rect(
            photo_x,
            photo_y,
            120,
            120
        )

        c.drawString(
            photo_x + 30,
            photo_y + 60,
            "PHOTO"
        )

    # =========================
    # NAME
    # =========================

    c.setFillColor(colors.black)

    c.setFont(
        "Helvetica-Bold",
        28
    )

    c.drawString(
        230,
        height - 90,
        resume_data.get(
            "name",
            ""
        )
    )

    c.setFont(
        "Helvetica",
        16
    )

    c.drawString(
        230,
        height - 120,
        "Computer Science Engineer"
    )

    # =========================
    # ABOUT ME
    # =========================

    c.setFont("Helvetica-Bold", 14)
    c.drawString(20, height - 270, "ABOUT ME")

    c.setFont("Helvetica", 9)

    sidebar_y = height - 290

    sidebar_y = draw_wrapped_text(
        c,
        resume_data.get(
            "summary",
            ""
        ),
        20,
        sidebar_y,
        22
    )
    # =========================
    # CONTACT
    # =========================

    sidebar_y -= 40

    c.setFont("Helvetica-Bold", 14)

    c.drawString(
        20,
        sidebar_y,
        "CONTACT"
    )

    sidebar_y -= 25

    c.setFont("Helvetica", 8)

    c.drawString(
        20,
        sidebar_y,
        resume_data.get(
            "email",
            ""
        )[:30]
    )

    sidebar_y -= 15

    c.drawString(
        20,
        sidebar_y,
        resume_data.get(
            "phone",
            ""
        )
    )

    sidebar_y -= 15

    c.drawString(
        20,
        sidebar_y,
        resume_data.get(
            "linkedin",
            ""
        )[:30]
    )

    # =========================
    # SKILLS
    # =========================

    sidebar_y -= 40

    c.setFont(
        "Helvetica-Bold",
        14
    )

    c.drawString(
        20,
        sidebar_y,
        "SKILLS"
    )

    sidebar_y -= 20

    c.setFont(
        "Helvetica",
        8
    )

    for skill in resume_data.get(
        "skills",
        []
    )[:10]:

        c.drawString(
            20,
            sidebar_y,
            f"• {skill}"
        )

        sidebar_y -= 12
    # =========================
    # EXPERIENCE
    # =========================

    c.setFont(
        "Helvetica-Bold",
        16
    )

    c.drawString(
        230,
        height - 180,
        "WORK EXPERIENCE"
    )

    y = height - 210

    c.setFont(
        "Helvetica",
        10
    )

    for exp in resume_data.get(
        "experience",
        []
    ):

        y = draw_wrapped_text(
            c,
            exp,
            230,
            y,
            60
        )

        y -= 5
    # =========================
    # EDUCATION
    # =========================

    c.setFont(
        "Helvetica-Bold",
        16
    )

    c.drawString(
        230,
        y - 10,
        "EDUCATION"
    )

    y -= 40

    c.setFont(
        "Helvetica",
        10
    )

    for edu in resume_data.get(
        "education",
        []
    ):

        y = draw_wrapped_text(
            c,
            edu,
            230,
            y,
            60
        )

        y -= 5


    # =========================
    # PROJECTS
    # =========================

    c.setFont(
        "Helvetica-Bold",
        16
    )

    c.drawString(
        230,
        y - 10,
        "PROJECTS"
    )

    y -= 40

    c.setFont(
        "Helvetica",
        10
    )

    for project in resume_data.get(
        "projects",
        []
    ):

        y = draw_wrapped_text(
            c,
            project,
            230,
            y,
            60
        )

        y -= 5

    # =========================
    # CERTIFICATIONS
    # =========================

    c.setFont(
        "Helvetica-Bold",
        16
    )

    c.drawString(
        230,
        y - 10,
        "CERTIFICATIONS"
    )

    y -= 40

    c.setFont(
        "Helvetica",
        10
    )

    for cert in resume_data.get(
        "certifications",
        []
    ):

        y = draw_wrapped_text(
            c,
            cert,
            230,
            y,
            60
        )

        y -= 5
    c.save()


    print(
        "PDF Exists:",
        os.path.exists(output_file)
    )

    print(
        "PDF Size:",
        os.path.getsize(output_file)
    )

    return output_file
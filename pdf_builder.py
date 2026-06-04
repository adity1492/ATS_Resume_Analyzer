from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


def create_pdf_resume(
    resume_content,
    output_file="optimized_resume.pdf"
):

    pdf = SimpleDocTemplate(
        output_file
    )

    styles = getSampleStyleSheet()

    story = []

    for line in resume_content.split("\n"):

        if line.strip():

            story.append(
                Paragraph(
                    line,
                    styles["Normal"]
                )
            )

            story.append(
                Spacer(1, 6)
            )

    pdf.build(story)

    return output_file
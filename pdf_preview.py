import fitz


def pdf_to_image(
    pdf_path,
    image_path="resume_preview.png"
):

    pdf = fitz.open(pdf_path)

    print(
        "TOTAL PAGES:",
        len(pdf)
    )

    if len(pdf) == 0:

        raise Exception(
            "Generated PDF contains 0 pages"
        )

    page = pdf[0]

    pix = page.get_pixmap(
        matrix=fitz.Matrix(
            2,
            2
        )
    )

    pix.save(
        image_path
    )

    return image_path
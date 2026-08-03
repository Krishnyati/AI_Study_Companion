from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(title, content):
    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph(f"<b>{title}</b>", styles["Title"]))

    story.append(Paragraph("<br/><br/>", styles["Normal"]))

    for line in content.split("\n"):

        if line.strip():

            story.append(
                Paragraph(line.replace("\n", "<br/>"), styles["BodyText"])
            )

    doc.build(story)

    buffer.seek(0)

    return buffer
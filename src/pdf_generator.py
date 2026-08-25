from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(topic, summary):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        f"Research Report: {topic}",
        styles["Title"]
    )

    content.append(title)
    content.append(Spacer(1, 12))

    report_text = Paragraph(
        summary.replace("\n", "<br/>"),
        styles["BodyText"]
    )

    content.append(report_text)

    doc.build(content)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf
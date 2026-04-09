from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(scan_data, filename="report.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("VulnScan Lite Report", styles['Title']))
    content.append(Spacer(1, 12))

    content.append(Paragraph(f"URL: {scan_data['url']}", styles['Normal']))
    content.append(Spacer(1, 10))

    content.append(Paragraph("Headers Analysis:", styles['Heading2']))
    for key, value in scan_data["headers"]["data"].items():
        content.append(Paragraph(f"{key}: {value}", styles['Normal']))

    content.append(Spacer(1, 10))

    content.append(Paragraph("SSL Info:", styles['Heading2']))
    content.append(Paragraph(str(scan_data["ssl"]), styles['Normal']))

    content.append(Spacer(1, 10))

    content.append(Paragraph("CMS Detection:", styles['Heading2']))
    content.append(Paragraph(str(scan_data["cms"]), styles['Normal']))

    doc.build(content)

    return filename
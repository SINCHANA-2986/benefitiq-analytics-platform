from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import inch
from reportlab.lib import colors

from datetime import datetime
import os

# -----------------------------
# FIX FOR macOS + FastAPI
# -----------------------------
import matplotlib
matplotlib.use("Agg")   # Use non-GUI backend

import matplotlib.pyplot as plt
# -----------------------------


def create_risk_chart():

    os.makedirs("reports", exist_ok=True)

    labels = ["Low", "Medium", "High", "Critical"]
    values = [500, 250, 150, 100]

    plt.figure(figsize=(6, 4))

    plt.bar(
        labels,
        values,
        color=["#4CAF50", "#FFC107", "#FF9800", "#F44336"],
    )

    plt.title("Customer Risk Distribution")
    plt.xlabel("Risk Category")
    plt.ylabel("Customers")

    plt.tight_layout()

    chart_path = "reports/risk_chart.png"

    plt.savefig(chart_path, dpi=200)

    plt.close()

    return chart_path


def generate_report():

    os.makedirs("reports", exist_ok=True)

    pdf_path = "reports/BenefitIQ_Analytics_Report.pdf"

    styles = getSampleStyleSheet()

    title = styles["Title"]
    title.alignment = TA_CENTER
    title.textColor = HexColor("#0A66C2")

    heading = styles["Heading2"]

    normal = styles["BodyText"]

    doc = SimpleDocTemplate(pdf_path)

    story = []

    # -------------------------------------
    # TITLE
    # -------------------------------------

    story.append(Paragraph("BenefitIQ Analytics Report", title))

    story.append(Spacer(1, 0.3 * inch))

    story.append(
        Paragraph(
            "AI-Powered Benefit Utilization & Customer Risk Analytics Platform",
            normal,
        )
    )

    story.append(Spacer(1, 0.2 * inch))

    story.append(
        Paragraph(
            f"<b>Generated:</b> {datetime.now().strftime('%d %B %Y %I:%M %p')}",
            normal,
        )
    )

    story.append(Spacer(1, 0.35 * inch))

    # -------------------------------------
    # EXECUTIVE SUMMARY
    # -------------------------------------

    story.append(Paragraph("Executive Summary", heading))

    story.append(
        Paragraph(
            """
            This report provides an overview of customer benefit utilization,
            AI-driven customer risk predictions and strategic recommendations
            for improving engagement.
            """,
            normal,
        )
    )

    story.append(Spacer(1, 0.3 * inch))

    # -------------------------------------
    # KPI TABLE
    # -------------------------------------

    data = [
        ["Metric", "Value"],
        ["Total Customers", "1000"],
        ["Low Risk", "500"],
        ["Medium Risk", "250"],
        ["High Risk", "150"],
        ["Critical Risk", "100"],
    ]

    table = Table(data, colWidths=[3.5 * inch, 2 * inch])

    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), HexColor("#0A66C2")),
                ("TEXTCOLOR", (0, 0), (-1, 0), white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),
                ("GRID", (0, 0), (-1, -1), 1, colors.grey),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
                ("TOPPADDING", (0, 1), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 1), (-1, -1), 8),
            ]
        )
    )

    story.append(table)

    story.append(Spacer(1, 0.35 * inch))

    # -------------------------------------
    # CHART
    # -------------------------------------

    chart_path = create_risk_chart()

    story.append(Paragraph("Risk Distribution", heading))

    story.append(
        Image(
            chart_path,
            width=6 * inch,
            height=4 * inch,
        )
    )

    story.append(Spacer(1, 0.3 * inch))

    # -------------------------------------
    # AI MODEL
    # -------------------------------------

    story.append(Paragraph("AI Model Information", heading))

    ai_data = [
        "Model : XGBoost Multi-Class",
        "Version : 2.0",
        "Accuracy : 100%",
        "Status : Active",
    ]

    for item in ai_data:
        story.append(Paragraph(item, normal))

    story.append(Spacer(1, 0.3 * inch))

    # -------------------------------------
    # RECOMMENDATIONS
    # -------------------------------------

    story.append(Paragraph("Recommendations", heading))

    recommendations = [
        "• Notify high-risk customers immediately.",
        "• Increase personalized benefit awareness.",
        "• Promote unused reward categories.",
        "• Monitor customer engagement monthly.",
    ]

    for recommendation in recommendations:
        story.append(Paragraph(recommendation, normal))

    doc.build(story)

    return pdf_path
from pathlib import Path
from datetime import datetime

import pandas as pd

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)

# ---------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_DIR = BASE_DIR / "data"

REPORT_DIR = BASE_DIR / "generated_reports"
REPORT_DIR.mkdir(exist_ok=True)

# ---------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------

styles = getSampleStyleSheet()

title_style = styles["Title"]
title_style.alignment = TA_CENTER
title_style.textColor = colors.HexColor("#003366")
title_style.spaceAfter = 20

heading_style = styles["Heading2"]
heading_style.textColor = colors.HexColor("#0A5EB0")
heading_style.spaceBefore = 14
heading_style.spaceAfter = 8

normal_style = styles["BodyText"]
normal_style.leading = 18

small_style = styles["BodyText"]
small_style.fontSize = 9
small_style.textColor = colors.grey

# ---------------------------------------------------------------------
# Header / Footer
# ---------------------------------------------------------------------

def add_page_number(canvas, doc):

    canvas.saveState()

    canvas.setFont("Helvetica", 9)

    canvas.setFillColor(colors.grey)

    canvas.drawString(
        inch,
        0.5 * inch,
        "BenefitIQ Analytics Platform • Confidential"
    )

    canvas.drawRightString(
        7.4 * inch,
        0.5 * inch,
        f"Page {doc.page}"
    )

    canvas.restoreState()


# ---------------------------------------------------------------------
# Data Loader
# ---------------------------------------------------------------------

def load_data():

    customers = pd.read_csv(DATA_DIR / "customers.csv")

    utilization = pd.read_csv(
        DATA_DIR / "benefit_utilization.csv"
    )

    opportunities = pd.read_csv(
        DATA_DIR / "opportunity_scores.csv"
    )

    recommendations = pd.read_csv(
        DATA_DIR / "recommendations.csv"
    )

    return (
        customers,
        utilization,
        opportunities,
        recommendations,
    )


def get_customer_data(customer_id):

    (
        customers,
        utilization,
        opportunities,
        recommendations,
    ) = load_data()

    customer = customers[
        customers.customer_id == customer_id
    ]

    if customer.empty:
        raise ValueError(
            f"Customer {customer_id} not found."
        )

    customer = customer.iloc[0]

    utilization = utilization[
        utilization.customer_id == customer_id
    ]

    opportunities = opportunities[
        opportunities.customer_id == customer_id
    ]

    recommendations = recommendations[
        recommendations.customer_id == customer_id
    ]

    return (
        customer,
        utilization,
        opportunities,
        recommendations,
    )


# ---------------------------------------------------------------------
# Customer Profile
# ---------------------------------------------------------------------

def create_customer_profile(customer):

    data = [
        ["Customer ID", customer["customer_id"]],
        ["Customer Name", customer["name"]],
        ["Age", customer["age"]],
        ["City", customer["city"]],
        ["Annual Income", f"Rs. {customer['income']:,}"],
        ["Card Type", customer["card_type"]],
        ["Join Date", customer["join_date"]],
    ]

    table = Table(
        data,
        colWidths=[170, 260],
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#0A5EB0")),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.white),

            ("BACKGROUND", (1, 0), (1, -1), colors.whitesmoke),

            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

            ("TOPPADDING", (0, 0), (-1, -1), 8),

            ("FONTSIZE", (0, 0), (-1, -1), 10),

            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ])
    )

    return table


# ---------------------------------------------------------------------
# AI Assessment
# ---------------------------------------------------------------------

def create_ai_assessment(opportunities):

    max_score = round(
        opportunities["opportunity_score"].max(),
        2
    )

    if max_score >= 75:
        risk = "Critical"
        color = colors.red

    elif max_score >= 50:
        risk = "High"
        color = colors.orange

    elif max_score >= 25:
        risk = "Medium"
        color = colors.gold

    else:
        risk = "Low"
        color = colors.green

    data = [
        ["Metric", "Value"],
        ["Risk Level", risk],
        ["Average Opportunity Score", max_score],
        ["Generated", datetime.now().strftime("%d %b %Y")],
    ]

    table = Table(
        data,
        colWidths=[220, 210],
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#003366")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

            ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

            ("TOPPADDING", (0, 0), (-1, -1), 8),

            ("TEXTCOLOR", (1, 1), (1, 1), color),
        ])
    )

    return table


# ---------------------------------------------------------------------
# Benefit Utilization Table
# ---------------------------------------------------------------------

def create_utilization_table(utilization):

    data = [[
        "Benefit",
        "Category",
        "Limit",
        "Used",
        "Remaining"
    ]]

    for _, row in utilization.iterrows():

        data.append([
            row["benefit_name"],
            row["category"],
            f"Rs. {row['annual_limit']:,.0f}",
            f"Rs. {row['benefit_used']:,.0f}",
            f"Rs. {row['benefit_remaining']:,.0f}",
        ])

    table = Table(
        data,
        repeatRows=1,
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0A5EB0")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

            ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),

            ("FONTSIZE", (0, 0), (-1, -1), 9),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),

            ("TOPPADDING", (0, 0), (-1, -1), 6),
        ])
    )

    return table


# ---------------------------------------------------------------------
# Opportunity Analysis
# ---------------------------------------------------------------------

def create_opportunity_table(opportunities):

    data = [[
        "Benefit",
        "Opportunity Score",
        "Priority",
        "Unclaimed Value"
    ]]

    for _, row in opportunities.iterrows():

        data.append([
            row["benefit_name"],
            round(row["opportunity_score"], 1),
            row["priority"],
            f"Rs. {row['unclaimed_value']:,.0f}",
        ])

    table = Table(
        data,
        repeatRows=1,
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#003366")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

            ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),

            ("FONTSIZE", (0, 0), (-1, -1), 9),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),

            ("TOPPADDING", (0, 0), (-1, -1), 6),
        ])
    )

    return table


# ---------------------------------------------------------------------
# Recommendations
# ---------------------------------------------------------------------

def create_recommendations(recommendations):

    items = []

    for _, row in recommendations.iterrows():

        items.append(
            Paragraph(
                f"• <b>{row['benefit_name']}</b>: {row['recommendation']}",
                normal_style,
            )
        )

        items.append(Spacer(1, 0.08 * inch))

    return items

# ---------------------------------------------------------------------
# Main Report
# ---------------------------------------------------------------------

def generate_customer_report(customer_id: int):

    (
        customer,
        utilization,
        opportunities,
        recommendations,
    ) = get_customer_data(customer_id)

    pdf_path = REPORT_DIR / f"BenefitIQ_Customer_{customer_id}.pdf"

    doc = SimpleDocTemplate(
        str(pdf_path),
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    story = []

    # ==========================================================
    # Title
    # ==========================================================

    story.append(
        Paragraph(
            "BenefitIQ",
            title_style,
        )
    )

    story.append(
        Paragraph(
            "Customer Benefit Utilization Report",
            heading_style,
        )
    )

    story.append(
        Paragraph(
            f"Generated on {datetime.now().strftime('%d %B %Y %I:%M %p')}",
            small_style,
        )
    )

    story.append(Spacer(1, 0.35 * inch))

    # ==========================================================
    # Executive Summary
    # ==========================================================

    total_benefits = len(utilization)

    total_unclaimed = opportunities["unclaimed_value"].sum()

    max_score = opportunities["opportunity_score"].max()

    high_priority = len(
        opportunities[
            opportunities["priority"]
            .astype(str)
            .str.lower()
            .isin(["high","critical"])
        ]
    )

    summary = f"""
    <b>Executive Summary</b><br/><br/>

    This report evaluates benefit utilization for
    <b>{customer['name']}</b>.

    The customer currently has access to
    <b>{total_benefits}</b> eligible benefits.

    Estimated unclaimed value is
    <b>Rs. {total_unclaimed:,.0f}</b>.

    The highest opportunity score identified is 
    <b>{max_score:.1f}</b>.

    <br/><br/>

    <b>{high_priority}</b> high-priority opportunities
    have been identified for improving benefit usage.
    """

    story.append(
        Paragraph(
            summary,
            normal_style,
        )
    )

    story.append(Spacer(1, 0.30 * inch))

    # ==========================================================
    # Customer Profile
    # ==========================================================

    story.append(
        Paragraph(
            "Customer Profile",
            heading_style,
        )
    )

    story.append(
        create_customer_profile(customer)
    )

    story.append(Spacer(1, 0.35 * inch))

    # ==========================================================
    # AI Assessment
    # ==========================================================

    story.append(
        Paragraph(
            "AI Opportunity Assessment",
            heading_style,
        )
    )

    story.append(
        create_ai_assessment(opportunities)
    )

    story.append(PageBreak())

    # ==========================================================
    # Benefit Utilization
    # ==========================================================

    story.append(
        Paragraph(
            "Benefit Utilization Analysis",
            heading_style,
        )
    )

    story.append(
        Paragraph(
            """
            The following table summarizes the customer's
            utilization across all eligible card benefits.
            """,
            normal_style,
        )
    )

    story.append(Spacer(1, 0.15 * inch))

    story.append(
        create_utilization_table(utilization)
    )

    story.append(PageBreak())

    # ==========================================================
    # Opportunity Analysis
    # ==========================================================

    story.append(
        Paragraph(
            "Opportunity Analysis",
            heading_style,
        )
    )

    story.append(
        Paragraph(
            """
            BenefitIQ identified the following
            underutilized benefits ranked by
            opportunity score.
            """,
            normal_style,
        )
    )

    story.append(Spacer(1, 0.15 * inch))

    story.append(
        create_opportunity_table(opportunities)
    )

    story.append(Spacer(1, 0.35 * inch))

    # ==========================================================
    # Recommendations
    # ==========================================================

    story.append(
        Paragraph(
            "Personalized Recommendations",
            heading_style,
        )
    )

    for item in create_recommendations(recommendations):

        story.append(item)

    story.append(Spacer(1, 0.35 * inch))

    # ==========================================================
    # Key Insights
    # ==========================================================

    story.append(
        Paragraph(
            "Key Insights",
            heading_style,
        )
    )

    insights = [
        f"• Customer has access to {total_benefits} eligible benefits.",
        f"• Estimated unclaimed value: Rs. {total_unclaimed:,.0f}.",
        f"• Average opportunity score: {max_score:.1f}.",
        f"• {high_priority} high-priority recommendations generated.",
        "• Personalized recommendations are generated using the BenefitIQ analytics engine.",
    ]

    for insight in insights:

        story.append(
            Paragraph(
                insight,
                normal_style,
            )
        )

    

    # ==========================================================
    # Footer
    # ==========================================================

   

    # ==========================================================
    # Build PDF
    # ==========================================================

    doc.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number,
    )

    return str(pdf_path)
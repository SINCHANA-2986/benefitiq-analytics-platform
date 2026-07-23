from fastapi import APIRouter
from fastapi.responses import FileResponse

from backend.reports.report_generator import generate_report
from backend.reports.customer_report import generate_customer_report

router = APIRouter(prefix="/reports", tags=["Reports"])


# Overall Analytics Report
@router.get("/pdf")
def download_pdf():

    pdf = generate_report()

    return FileResponse(
        pdf,
        media_type="application/pdf",
        filename="BenefitIQ_Analytics_Report.pdf",
    )


# Customer-Specific Report
@router.get("/customer/{customer_id}")
def download_customer_report(customer_id: int):

    pdf = generate_customer_report(customer_id)

    return FileResponse(
        pdf,
        media_type="application/pdf",
        filename=f"BenefitIQ_Customer_{customer_id}.pdf",
    )
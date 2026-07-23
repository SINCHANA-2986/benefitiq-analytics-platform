from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.customers import router as customer_router
from backend.api.recommendations import router as recommendation_router
from backend.api.analytics import router as analytics_router
from backend.api import reports

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://localhost:5176",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(customer_router)
app.include_router(recommendation_router)
app.include_router(analytics_router)
app.include_router(reports.router)   # <-- Add this line

@app.get("/")
def root():
    return {"message": "BenefitIQ API is running!"}
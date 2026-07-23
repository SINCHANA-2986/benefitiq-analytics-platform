from fastapi import APIRouter
import pandas as pd

router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"]
)


@router.get("/")
def get_recommendations():
    recommendations = pd.read_csv("data/recommendations.csv")
    return recommendations.to_dict(orient="records")
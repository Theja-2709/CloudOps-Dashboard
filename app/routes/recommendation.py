from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.models.recommendation import Recommendation

from app.schemas.recommendation import (
    RecommendationCreate
)

router = APIRouter()


@router.post("/recommendations")
def create_recommendation(
    recommendation: RecommendationCreate,
    db: Session = Depends(get_db)
):

    db_recommendation = Recommendation(
        resource_name=recommendation.resource_name,
        resource_type=recommendation.resource_type,
        current_usage=recommendation.current_usage,
        recommendation=recommendation.recommendation,
        monthly_savings=recommendation.monthly_savings
    )

    db.add(db_recommendation)

    db.commit()

    db.refresh(db_recommendation)

    return db_recommendation


@router.get("/recommendations")
def get_recommendations(
    db: Session = Depends(get_db)
):

    return (
        db.query(Recommendation)
        .all()
    )
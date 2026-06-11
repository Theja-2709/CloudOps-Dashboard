from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.dependencies import get_db

from app.models.server import Server
from app.models.recommendation import Recommendation

router = APIRouter()


@router.get("/dashboard")
def get_dashboard(
    db: Session = Depends(get_db)
):

    total_servers = (
        db.query(Server)
        .count()
    )

    total_recommendations = (
        db.query(Recommendation)
        .count()
    )

    potential_monthly_savings = (
        db.query(
            func.sum(
                Recommendation.monthly_savings
            )
        ).scalar()
    )

    return {
        "total_servers": total_servers,
        "total_recommendations": total_recommendations,
        "potential_monthly_savings":
            potential_monthly_savings or 0
    }
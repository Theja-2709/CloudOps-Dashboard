from pydantic import BaseModel


class RecommendationCreate(BaseModel):

    resource_name: str

    resource_type: str

    current_usage: float

    recommendation: str

    monthly_savings: float


class RecommendationResponse(
    RecommendationCreate
):

    id: int

    class Config:
        from_attributes = True
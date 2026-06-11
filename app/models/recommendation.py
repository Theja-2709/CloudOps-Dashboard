from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.models.server import Base


class Recommendation(Base):

    __tablename__ = "recommendations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    resource_name = Column(String)

    resource_type = Column(String)

    current_usage = Column(Float)

    recommendation = Column(String)

    monthly_savings = Column(Float)
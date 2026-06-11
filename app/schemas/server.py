from pydantic import BaseModel


class ServerCreate(BaseModel):
    name: str
    environment: str
    cpu_usage: float
    memory_usage: float


class ServerResponse(ServerCreate):
    id: int

    class Config:
        from_attributes = True
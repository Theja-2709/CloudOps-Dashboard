from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.server import Server
from app.schemas.server import ServerCreate
from app.database.dependencies import get_db

router = APIRouter()


@router.post("/servers")
def create_server(
    server: ServerCreate,
    db: Session = Depends(get_db)
):

    new_server = Server(
        name=server.name,
        environment=server.environment,
        cpu_usage=server.cpu_usage,
        memory_usage=server.memory_usage
    )

    db.add(new_server)
    db.commit()
    db.refresh(new_server)

    return new_server


@router.get("/servers")
def get_servers(
    db: Session = Depends(get_db)
):
    return db.query(Server).all()


@router.get("/servers/{server_id}")
def get_server(
    server_id: int,
    db: Session = Depends(get_db)
):

    server = (
        db.query(Server)
        .filter(Server.id == server_id)
        .first()
    )

    if not server:
        raise HTTPException(
            status_code=404,
            detail="Server not found"
        )

    return server

@router.put("/servers/{server_id}")
def update_server(
    server_id: int,
    server: ServerCreate,
    db: Session = Depends(get_db)
):

    db_server = (
        db.query(Server)
        .filter(Server.id == server_id)
        .first()
    )

    if not db_server:
        raise HTTPException(
            status_code=404,
            detail="Server not found"
        )

    db_server.name = server.name
    db_server.environment = server.environment
    db_server.cpu_usage = server.cpu_usage
    db_server.memory_usage = server.memory_usage

    db.commit()
    db.refresh(db_server)

    return db_server


@router.delete("/servers/{server_id}")
def delete_server(
    server_id: int,
    db: Session = Depends(get_db)
):

    server = (
        db.query(Server)
        .filter(Server.id == server_id)
        .first()
    )

    if not server:
        raise HTTPException(
            status_code=404,
            detail="Server not found"
        )

    db.delete(server)
    db.commit()

    return {
        "message": "Server deleted"
    }
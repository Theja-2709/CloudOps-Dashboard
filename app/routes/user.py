# from fastapi import APIRouter
# from fastapi import Depends
# from sqlalchemy.orm import Session

# from app.database.dependencies import get_db
# from app.services.auth import get_current_user
# from fastapi.security import OAuth2PasswordRequestForm

# from app.models.user import User

# from app.schemas.user import UserCreate

# from app.services.security import hash_password
# from app.schemas.user import UserLogin
# from app.services.security import (
#     verify_password,
#     create_access_token
# )

# router = APIRouter()


# @router.post("/register")
# def register_user(
#     user: UserCreate,
#     db: Session = Depends(get_db)
# ):

#     db_user = User(
#         username=user.username,
#         email=user.email,
#         password=hash_password(
#             user.password
#         )
#     )

#     db.add(db_user)

#     db.commit()

#     db.refresh(db_user)

#     return {
#         "message": "User registered successfully"
#     }

# # @router.post("/login")
# # def login_user(
# #     user: UserLogin,
# #     db: Session = Depends(get_db)
# # ):

# #     db_user = (
# #         db.query(User)
# #         .filter(User.email == user.email)
# #         .first()
# #     )

# #     if not db_user:
# #         return {
# #             "message": "Invalid credentials"
# #         }

# #     if not verify_password(
# #         user.password,
# #         db_user.password
# #     ):
# #         return {
# #             "message": "Invalid credentials"
# #         }

# #     token = create_access_token(
# #         {
# #             "sub": db_user.email
# #         }
# #     )

# #     return {
# #         "access_token": token,
# #         "token_type": "bearer"
# #     }

# @router.post("/login")
# def login_user(
#     form_data: OAuth2PasswordRequestForm = Depends(),
#     db: Session = Depends(get_db)
# ):

#     db_user = (
#         db.query(User)
#         .filter(User.email == form_data.username)
#         .first()
#     )

#     if not db_user:
#         return {"message": "Invalid credentials"}

#     if not verify_password(
#         form_data.password,
#         db_user.password
#     ):
#         return {"message": "Invalid credentials"}

#     token = create_access_token(
#         {
#             "sub": db_user.email
#         }
#     )

#     return {
#         "access_token": token,
#         "token_type": "bearer"
#     }

# @router.get("/profile")
# def get_profile(
#     current_user: str = Depends(
#         get_current_user
#     )
# ):

#     return {
#         "email": current_user
#     }

# @router.get("/profile")
# def get_profile(
#     current_user: str = Depends(get_current_user)
# ):
#     return {
#         "email": current_user
#     }
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.database.dependencies import get_db
from app.services.auth import get_current_user

from app.models.user import User
from app.schemas.user import UserCreate

from app.services.security import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter()


@router.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    db_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return {
        "message": "User registered successfully"
    }


@router.post("/login")
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    db_user = (
        db.query(User)
        .filter(User.email == form_data.username)
        .first()
    )

    if not db_user:
        return {
            "message": "Invalid credentials"
        }

    if not verify_password(
        form_data.password,
        db_user.password
    ):
        return {
            "message": "Invalid credentials"
        }

    token = create_access_token(
        {
            "sub": db_user.email
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.get("/profile")
def get_profile(
    current_user: str = Depends(get_current_user)
):
    return {
        "email": current_user
    }
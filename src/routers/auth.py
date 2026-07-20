"""
Docstring for routers.auth
"""

from typing import Annotated
from datetime import timedelta
from datetime import datetime

from fastapi import APIRouter
from fastapi import Form
from fastapi import Depends
from fastapi import status
from fastapi import Response
from fastapi.exceptions import HTTPException

from schemas.auth import OAuth2CustomPasswordBearer
from schemas.auth import OAuth2CustomPasswordRequestForm
from schemas.auth import OAuth2PasswordRequestForm


router = APIRouter(
    # prefix="/auth",
    tags=["auth"],
)


SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    return "Hello"
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + expires_delta
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


@router.post("/register")
async def auth_register_post(
    form_data: Annotated[
        OAuth2PasswordRequestForm,
        Depends(OAuth2CustomPasswordRequestForm),
    ],
):
    """
    Docstring for auth_register_post
    """
    # user = authenticate_user(
    #     fake_users_db, form_data.email, form_data.password,
    # )
    # user = None
    # if not user:
    #     raise HTTPException(
    #         status_code=status.HTTP_401_UNAUTHORIZED,
    #         detail="Incorrect username or password",
    #         headers={"WWW-Authenticate": "Bearer"},
    #     )
    print("??", form_data.username)
    print("??", form_data.password)
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": form_data.username},
        expires_delta=access_token_expires,
    )
    return Response(
        headers={"WWW-Authenticate": f"Bearer {access_token}"},
    )


@router.post("/token")
async def auth_token_post(
    token: Annotated[str, Depends(OAuth2CustomPasswordBearer)],
):
    """
    Docstring for auth_token_post
    """
    print('????', token)
    return token

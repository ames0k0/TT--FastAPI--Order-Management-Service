"""
Docstring for routers.auth
"""

from fastapi import APIRouter


router = APIRouter(
    # prefix="/auth",
    tags=["auth"],
)


@router.post("/register")
async def auth_register_post():
    """
    Docstring for auth_register_post
    """


@router.post("/token")
async def auth_token_post():
    """
    Docstring for auth_token_post
    """

"""
Docstring for routers.orders
"""

from fastapi import APIRouter


router = APIRouter(
    prefix="/orders",
    tags=["orders"],
)


@router.post("")
async def orders_post():
    """
    Docstring for orders_post
    """


@router.patch("/{order_id}")
async def orders_order_patch():
    """
    Docstring for orders_order_patch
    """


@router.get("/{order_id}")
async def orders_order_get():
    """
    Docstring for orders_order_get
    """


@router.get("/user/{user_id}")
async def orders_user_get():
    """
    Docstring for orders_user_get
    """

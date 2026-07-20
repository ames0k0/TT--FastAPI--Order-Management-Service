"""
Docstring for main
"""

from fastapi import FastAPI

from routers import auth
from routers import orders


app = FastAPI(
    title="Сервис управления заказами",
    description="""
    Сервис управления заказами на FastAPI,
    поддерживающий аутентификацию, работу с очередями сообщений,
    кеширование и фоновую обработку задач.
    """,
)

app.include_router(auth.router)
app.include_router(orders.router)

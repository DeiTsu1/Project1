from contextlib import asynccontextmanager

from fastapi import FastAPI

from project1.repositories import PetRepository, UserRepository
from project1.router import router
from project1.services import ArticleService, PetService, UserService


@asynccontextmanager
async def lifespan(app: FastAPI):
    from project1.db import engine, init_db, session

    # Инициализация (запуск приложения)
    await init_db()

    app.state.session = session

    yield
    # Освождение ресурсов (остановка приложения)
    await engine.dispose()


app = FastAPI(lifespan=lifespan)

user_repository = UserRepository()
app.state.user_service = UserService(user_repository)

pet_repository = PetRepository()
app.state.pet_service = PetService(pet_repository, user_repository)


app.state.article_service = ArticleService(user_repository)


app.include_router(router)
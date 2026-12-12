from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from project1.models import Article, Pet, User, UserRole
from project1.repositories import PetRepository, UserRepository
from project1.schemas import (
    ArticleCreate,
    ArticleResponse,
    PetCreate,
    PetResponse,
    UserCreate,
)


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.__user_repository = user_repository

    async def signup(self, user: UserCreate, session: AsyncSession) -> User:
        all_users = await self.__user_repository.get_all(session)

        if len(all_users) == 0:
            role = UserRole.ADMIN
        else:
            role = UserRole.USER

        model = User(
            # id=0,
            login=user.login,
            name=user.name,
            role=role,
            email=user.email,
            password=user.password,
        )

        await self.__user_repository.save(model, session)

        return model

    async def get_by_id(self, id: int, session: AsyncSession) -> User:
        model = await self.__user_repository.get_by_id(id, session)
        if model is None:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail="User was not found",
            )
        return model

    async def get_all(self, session: AsyncSession) -> list[User]:
        return await self.__user_repository.get_all(session)

class ArticleService:
    def __init__(self, user_repository: UserRepository):
        self.__user_repository = user_repository

    async def create(self, user_id: int, body: ArticleCreate, session: AsyncSession):
        user_exists = await self.__user_repository.exists_by_id(user_id, session)
        if not user_exists:
            raise HTTPException(status.HTTP_404_NOT_FOUND)
       
        model = Article(
          title = body.title,
          content = body.content,
          author_id = user_id  
        )
        session.add(model)
        await session.commit()
        
        return model

    async def get_by_user(self, user_id: int, session: AsyncSession) -> list[ArticleResponse]:
        user = await self.__user_repository.get_by_id(user_id, session)

        if user is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User was not found")

        articles = await user.awaitable_attrs.articles
        return [ArticleResponse(id=a.id, title=a.title, content=a.content)for a in articles]


class PetService:
    def __init__(self, pet_repository: PetRepository, user_repository: UserRepository):
        self.__pet_repository = pet_repository
        self.__user_repository = user_repository

    async def create(self, pet: PetCreate, session: AsyncSession) -> Pet:
        user = await self.__user_repository.get_by_id(pet.owner_id, session)

        if user is None:
                raise HTTPException(
                    status.HTTP_404_NOT_FOUND,
                    detail="User was not found"
                )
        
        
        model = Pet(
            name=pet.name,
            species=pet.species,
            owner_id=pet.owner_id,
        )
        await self.__pet_repository.save(model, session)
        return model



    async def get_by_id(self, id: int, session: AsyncSession) -> Pet:
        model = await self.__pet_repository.get_by_id(id, session)
        if model is None:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail="Pet was not found",
            )
        return model

    async def get_all(self, session: AsyncSession) -> list[Pet]:
        return await self.__pet_repository.get_all(session)

    async def get_by_user(self, user_id: int, session: AsyncSession) -> list[PetResponse]:
            user = await self.__user_repository.get_by_id(user_id, session)
    
            if user is None:
                raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User was not found")
    
            pets = await user.awaitable_attrs.pets
            return [PetResponse(id=a.id, name=a.name, species=a.species, owner_id=a.owner_id )for a in pets]

    
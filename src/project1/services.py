from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from project1.models import Pet, User, UserRole
from project1.repositories import PetRepository, UserRepository
from project1.schemas import PetCreate, UserCreate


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


class PetService:
    def __init__(self, pet_repository: PetRepository):
        self.__pet_repository = pet_repository

    async def create(self, pet: PetCreate, session: AsyncSession) -> Pet:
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
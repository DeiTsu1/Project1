from enum import StrEnum

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

from project1.db import Base


class UserRole(StrEnum):
    USER = "USER"
    ADMIN = "ADMIN"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    login: Mapped[str]
    name: Mapped[str]
    role: Mapped[UserRole]
    email: Mapped[str]
    password: Mapped[str]

    articles: Mapped[list["Article"]] = relationship()
    pets: Mapped[list["Pet"]] = relationship()

class Article(Base):
    __tablename__ = "articles"

    id: Mapped[int]= mapped_column(primary_key=True)
    title:  Mapped[str]
    content:  Mapped[str]
    author_id:   Mapped[int]  = mapped_column(ForeignKey("users.id"))
    author: Mapped[User] = relationship()

class Pet(Base):
    __tablename__ = "pets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    species: Mapped[str]
    
    owner_id: Mapped[int]  = mapped_column(ForeignKey("users.id"))
    owner: Mapped[User] = relationship()
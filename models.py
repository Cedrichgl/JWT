from db import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Column, Integer, String

class User(Base):
    __tablename__ = "users"
    id:Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email:Mapped[str] = mapped_column(String, unique=True)
    hashed_mdp:Mapped[str] = mapped_column(String)
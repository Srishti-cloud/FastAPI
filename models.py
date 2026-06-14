from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(200), nullable=True)
    username = Column(String(45), nullable=True)
    first_name = Column(String(45), nullable=True)
    last_name = Column(String(45), nullable=True)
    hashed_password = Column(String(200), nullable=True)
    is_active = Column(Integer, nullable=True)  # Matches `int(1)` in MySQL
    role = Column(String(45), nullable=True)
    phone_number = Column(String(15), nullable=True)
    # Relationship with todos


class Todos(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=True)
    description = Column(String(200), nullable=True)
    priority = Column(Integer, nullable=True)  # Matches `int(1)` in MySQL
    complete = Column(Integer, nullable=True)  # Matches `int(1)` in MySQL
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    # Relationship with users

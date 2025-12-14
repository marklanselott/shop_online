from sqlalchemy import Column, String, Boolean, ForeignKey, UUID, Integer
from .database import Base
import uuid

class User:
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    login = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Company(Base):
    __tablename__ = "company"

    idcompany = Column(Integer, primary_key=True, index=True)
    name = Column(String(45), nullable=True)

    # Relationships
    users = relationship("User", back_populates="company")
    storages = relationship("Storage", back_populates="company")
    histories = relationship("History", back_populates="company")

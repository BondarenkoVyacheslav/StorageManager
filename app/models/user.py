from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "user"

    iduser = Column(Integer, primary_key=True, index=True)
    name = Column(String(45), nullable=True)
    email = Column(String(45), nullable=True)
    password = Column(String(45), nullable=True)
    role = Column(String(45), nullable=True)
    company_idcompany = Column(Integer, ForeignKey("company.idcompany"), nullable=False)

    # Relationships
    company = relationship("Company", back_populates="users")
    histories = relationship("History", back_populates="user")

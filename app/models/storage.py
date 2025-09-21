from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Storage(Base):
    __tablename__ = "storage"

    idstorage = Column(Integer, primary_key=True, index=True)
    name = Column(String(45), nullable=True)
    description = Column(String(45), nullable=True)
    company_idcompany = Column(Integer, ForeignKey("company.idcompany"), nullable=False)

    # Relationships
    company = relationship("Company", back_populates="storages")
    items = relationship("Item", back_populates="storage")
    histories = relationship("History", back_populates="storage")

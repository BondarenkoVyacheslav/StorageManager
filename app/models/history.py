from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class History(Base):
    __tablename__ = "history"

    time = Column(DateTime, primary_key=True)
    user_iduser = Column(Integer, ForeignKey("user.iduser"), nullable=False)
    company_idcompany = Column(Integer, ForeignKey("company.idcompany"), nullable=False)
    storage_idstorage = Column(Integer, ForeignKey("storage.idstorage"), nullable=False)
    item_iditem = Column(Integer, ForeignKey("item.iditem"), nullable=False)

    # Relationships
    user = relationship("User", back_populates="histories")
    company = relationship("Company", back_populates="histories")
    storage = relationship("Storage", back_populates="histories")
    item = relationship("Item", back_populates="histories")

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Item(Base):
    __tablename__ = "item"

    iditem = Column(Integer, primary_key=True, index=True)
    name = Column(String(45), nullable=True)
    description = Column(String(45), nullable=True)
    storage_idstorage = Column(Integer, ForeignKey("storage.idstorage"), nullable=False)
    state = Column(String(45), nullable=True)

    # Relationships
    storage = relationship("Storage", back_populates="items")
    histories = relationship("History", back_populates="item")

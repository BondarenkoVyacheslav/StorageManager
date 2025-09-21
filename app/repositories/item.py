from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate
from .base import BaseRepository


class ItemRepository(BaseRepository[Item, ItemCreate, ItemUpdate]):
    def __init__(self):
        super().__init__(Item)

    def get(self, db: Session, id: int) -> Optional[Item]:
        return db.query(Item).filter(Item.iditem == id).first()

    def get_by_storage(self, db: Session, *, storage_id: int) -> List[Item]:
        return db.query(Item).filter(Item.storage_idstorage == storage_id).all()

    def get_by_state(self, db: Session, *, state: str) -> List[Item]:
        return db.query(Item).filter(Item.state == state).all()

    def remove(self, db: Session, *, id: int) -> Optional[Item]:
        obj = db.query(Item).filter(Item.iditem == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj


item_repo = ItemRepository()

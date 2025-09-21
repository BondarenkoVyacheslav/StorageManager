from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.storage import Storage
from app.schemas.storage import StorageCreate, StorageUpdate
from .base import BaseRepository


class StorageRepository(BaseRepository[Storage, StorageCreate, StorageUpdate]):
    def __init__(self):
        super().__init__(Storage)

    def get(self, db: Session, id: int) -> Optional[Storage]:
        return db.query(Storage).filter(Storage.idstorage == id).first()

    def get_by_company(self, db: Session, *, company_id: int) -> List[Storage]:
        return db.query(Storage).filter(Storage.company_idcompany == company_id).all()

    def remove(self, db: Session, *, id: int) -> Optional[Storage]:
        obj = db.query(Storage).filter(Storage.idstorage == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj


storage_repo = StorageRepository()

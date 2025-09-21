from typing import Optional, List
from datetime import datetime
from sqlalchemy.orm import Session

from app.models.history import History
from app.schemas.history import HistoryCreate
from .base import BaseRepository


class HistoryRepository(BaseRepository[History, HistoryCreate, HistoryCreate]):
    def __init__(self):
        super().__init__(History)

    def get(self, db: Session, time: datetime) -> Optional[History]:
        return db.query(History).filter(History.time == time).first()

    def get_by_user(self, db: Session, *, user_id: int) -> List[History]:
        return db.query(History).filter(History.user_iduser == user_id).all()

    def get_by_item(self, db: Session, *, item_id: int) -> List[History]:
        return db.query(History).filter(History.item_iditem == item_id).all()

    def get_by_company(self, db: Session, *, company_id: int) -> List[History]:
        return db.query(History).filter(History.company_idcompany == company_id).all()

    def remove(self, db: Session, *, time: datetime) -> Optional[History]:
        obj = db.query(History).filter(History.time == time).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj


history_repo = HistoryRepository()

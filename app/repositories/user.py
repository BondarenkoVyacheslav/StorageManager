from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from .base import BaseRepository


class UserRepository(BaseRepository[User, UserCreate, UserUpdate]):
    def __init__(self):
        super().__init__(User)

    def get(self, db: Session, id: int) -> Optional[User]:
        return db.query(User).filter(User.iduser == id).first()

    def get_by_email(self, db: Session, *, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email).first()

    def get_by_company(self, db: Session, *, company_id: int) -> List[User]:
        return db.query(User).filter(User.company_idcompany == company_id).all()

    def remove(self, db: Session, *, id: int) -> Optional[User]:
        obj = db.query(User).filter(User.iduser == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj


user_repo = UserRepository()

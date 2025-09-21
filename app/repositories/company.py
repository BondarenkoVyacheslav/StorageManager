from typing import Optional
from sqlalchemy.orm import Session

from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate
from .base import BaseRepository


class CompanyRepository(BaseRepository[Company, CompanyCreate, CompanyUpdate]):
    def __init__(self):
        super().__init__(Company)

    def get(self, db: Session, id: int) -> Optional[Company]:
        return db.query(Company).filter(Company.idcompany == id).first()

    def get_by_name(self, db: Session, *, name: str) -> Optional[Company]:
        return db.query(Company).filter(Company.name == name).first()

    def remove(self, db: Session, *, id: int) -> Optional[Company]:
        obj = db.query(Company).filter(Company.idcompany == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj


company_repo = CompanyRepository()

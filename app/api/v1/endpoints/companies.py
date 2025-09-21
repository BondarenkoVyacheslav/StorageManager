from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.repositories.company import company_repo

router = APIRouter()


@router.get("/", response_model=List[schemas.Company])
def read_companies(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve companies.
    """
    companies = company_repo.get_multi(db, skip=skip, limit=limit)
    return companies


@router.post("/", response_model=schemas.Company)
def create_company(
    *,
    db: Session = Depends(get_db),
    company_in: schemas.CompanyCreate,
) -> Any:
    """
    Create new company.
    """
    company = company_repo.create(db=db, obj_in=company_in)
    return company


@router.put("/{id}", response_model=schemas.Company)
def update_company(
    *,
    db: Session = Depends(get_db),
    id: int,
    company_in: schemas.CompanyUpdate,
) -> Any:
    """
    Update a company.
    """
    company = company_repo.get(db=db, id=id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    company = company_repo.update(db=db, db_obj=company, obj_in=company_in)
    return company


@router.get("/{id}", response_model=schemas.Company)
def read_company(
    *,
    db: Session = Depends(get_db),
    id: int,
) -> Any:
    """
    Get company by ID.
    """
    company = company_repo.get(db=db, id=id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company


@router.delete("/{id}", response_model=schemas.Company)
def delete_company(
    *,
    db: Session = Depends(get_db),
    id: int,
) -> Any:
    """
    Delete a company.
    """
    company = company_repo.get(db=db, id=id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    company = company_repo.remove(db=db, id=id)
    return company

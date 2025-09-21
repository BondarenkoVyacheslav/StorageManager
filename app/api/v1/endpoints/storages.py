from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.repositories.storage import storage_repo

router = APIRouter()


@router.get("/", response_model=List[schemas.Storage])
def read_storages(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve storages.
    """
    storages = storage_repo.get_multi(db, skip=skip, limit=limit)
    return storages


@router.post("/", response_model=schemas.Storage)
def create_storage(
    *,
    db: Session = Depends(get_db),
    storage_in: schemas.StorageCreate,
) -> Any:
    """
    Create new storage.
    """
    storage = storage_repo.create(db=db, obj_in=storage_in)
    return storage


@router.put("/{id}", response_model=schemas.Storage)
def update_storage(
    *,
    db: Session = Depends(get_db),
    id: int,
    storage_in: schemas.StorageUpdate,
) -> Any:
    """
    Update a storage.
    """
    storage = storage_repo.get(db=db, id=id)
    if not storage:
        raise HTTPException(status_code=404, detail="Storage not found")
    storage = storage_repo.update(db=db, db_obj=storage, obj_in=storage_in)
    return storage


@router.get("/{id}", response_model=schemas.Storage)
def read_storage(
    *,
    db: Session = Depends(get_db),
    id: int,
) -> Any:
    """
    Get storage by ID.
    """
    storage = storage_repo.get(db=db, id=id)
    if not storage:
        raise HTTPException(status_code=404, detail="Storage not found")
    return storage


@router.delete("/{id}", response_model=schemas.Storage)
def delete_storage(
    *,
    db: Session = Depends(get_db),
    id: int,
) -> Any:
    """
    Delete a storage.
    """
    storage = storage_repo.get(db=db, id=id)
    if not storage:
        raise HTTPException(status_code=404, detail="Storage not found")
    storage = storage_repo.remove(db=db, id=id)
    return storage


@router.get("/company/{company_id}", response_model=List[schemas.Storage])
def read_storages_by_company(
    *,
    db: Session = Depends(get_db),
    company_id: int,
) -> Any:
    """
    Get storages by company ID.
    """
    storages = storage_repo.get_by_company(db=db, company_id=company_id)
    return storages

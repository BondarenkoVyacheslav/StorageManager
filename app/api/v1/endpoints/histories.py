from typing import Any, List
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.repositories.history import history_repo

router = APIRouter()


@router.get("/", response_model=List[schemas.History])
def read_histories(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve histories.
    """
    histories = history_repo.get_multi(db, skip=skip, limit=limit)
    return histories


@router.post("/", response_model=schemas.History)
def create_history(
    *,
    db: Session = Depends(get_db),
    history_in: schemas.HistoryCreate,
) -> Any:
    """
    Create new history record.
    """
    history = history_repo.create(db=db, obj_in=history_in)
    return history


@router.get("/user/{user_id}", response_model=List[schemas.History])
def read_histories_by_user(
    *,
    db: Session = Depends(get_db),
    user_id: int,
) -> Any:
    """
    Get histories by user ID.
    """
    histories = history_repo.get_by_user(db=db, user_id=user_id)
    return histories


@router.get("/item/{item_id}", response_model=List[schemas.History])
def read_histories_by_item(
    *,
    db: Session = Depends(get_db),
    item_id: int,
) -> Any:
    """
    Get histories by item ID.
    """
    histories = history_repo.get_by_item(db=db, item_id=item_id)
    return histories


@router.get("/company/{company_id}", response_model=List[schemas.History])
def read_histories_by_company(
    *,
    db: Session = Depends(get_db),
    company_id: int,
) -> Any:
    """
    Get histories by company ID.
    """
    histories = history_repo.get_by_company(db=db, company_id=company_id)
    return histories


@router.delete("/{time}", response_model=schemas.History)
def delete_history(
    *,
    db: Session = Depends(get_db),
    time: datetime,
) -> Any:
    """
    Delete a history record.
    """
    history = history_repo.get(db=db, time=time)
    if not history:
        raise HTTPException(status_code=404, detail="History record not found")
    history = history_repo.remove(db=db, time=time)
    return history

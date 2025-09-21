from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.repositories.user import user_repo

router = APIRouter()


@router.get("/", response_model=List[schemas.User])
def read_users(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve users.
    """
    users = user_repo.get_multi(db, skip=skip, limit=limit)
    return users


@router.post("/", response_model=schemas.User)
def create_user(
    *,
    db: Session = Depends(get_db),
    user_in: schemas.UserCreate,
) -> Any:
    """
    Create new user.
    """
    user = user_repo.get_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )
    user = user_repo.create(db=db, obj_in=user_in)
    return user


@router.put("/{id}", response_model=schemas.User)
def update_user(
    *,
    db: Session = Depends(get_db),
    id: int,
    user_in: schemas.UserUpdate,
) -> Any:
    """
    Update a user.
    """
    user = user_repo.get(db=db, id=id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user = user_repo.update(db=db, db_obj=user, obj_in=user_in)
    return user


@router.get("/{id}", response_model=schemas.User)
def read_user(
    *,
    db: Session = Depends(get_db),
    id: int,
) -> Any:
    """
    Get user by ID.
    """
    user = user_repo.get(db=db, id=id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{id}", response_model=schemas.User)
def delete_user(
    *,
    db: Session = Depends(get_db),
    id: int,
) -> Any:
    """
    Delete a user.
    """
    user = user_repo.get(db=db, id=id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user = user_repo.remove(db=db, id=id)
    return user


@router.get("/company/{company_id}", response_model=List[schemas.User])
def read_users_by_company(
    *,
    db: Session = Depends(get_db),
    company_id: int,
) -> Any:
    """
    Get users by company ID.
    """
    users = user_repo.get_by_company(db=db, company_id=company_id)
    return users

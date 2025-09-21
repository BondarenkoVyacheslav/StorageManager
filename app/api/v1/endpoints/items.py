from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.repositories.item import item_repo

router = APIRouter()


@router.get("/", response_model=List[schemas.Item])
def read_items(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve items.
    """
    items = item_repo.get_multi(db, skip=skip, limit=limit)
    return items


@router.post("/", response_model=schemas.Item)
def create_item(
    *,
    db: Session = Depends(get_db),
    item_in: schemas.ItemCreate,
) -> Any:
    """
    Create new item.
    """
    item = item_repo.create(db=db, obj_in=item_in)
    return item


@router.put("/{id}", response_model=schemas.Item)
def update_item(
    *,
    db: Session = Depends(get_db),
    id: int,
    item_in: schemas.ItemUpdate,
) -> Any:
    """
    Update an item.
    """
    item = item_repo.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item = item_repo.update(db=db, db_obj=item, obj_in=item_in)
    return item


@router.get("/{id}", response_model=schemas.Item)
def read_item(
    *,
    db: Session = Depends(get_db),
    id: int,
) -> Any:
    """
    Get item by ID.
    """
    item = item_repo.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.delete("/{id}", response_model=schemas.Item)
def delete_item(
    *,
    db: Session = Depends(get_db),
    id: int,
) -> Any:
    """
    Delete an item.
    """
    item = item_repo.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item = item_repo.remove(db=db, id=id)
    return item


@router.get("/storage/{storage_id}", response_model=List[schemas.Item])
def read_items_by_storage(
    *,
    db: Session = Depends(get_db),
    storage_id: int,
) -> Any:
    """
    Get items by storage ID.
    """
    items = item_repo.get_by_storage(db=db, storage_id=storage_id)
    return items


@router.get("/state/{state}", response_model=List[schemas.Item])
def read_items_by_state(
    *,
    db: Session = Depends(get_db),
    state: str,
) -> Any:
    """
    Get items by state.
    """
    items = item_repo.get_by_state(db=db, state=state)
    return items

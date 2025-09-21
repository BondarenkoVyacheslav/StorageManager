from typing import Optional
from pydantic import BaseModel, ConfigDict


class ItemBase(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    state: Optional[str] = None


class ItemCreate(ItemBase):
    storage_idstorage: int


class ItemUpdate(ItemBase):
    pass


class Item(ItemBase):
    iditem: int
    storage_idstorage: int
    model_config = ConfigDict(from_attributes=True)

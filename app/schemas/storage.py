from typing import Optional
from pydantic import BaseModel, ConfigDict


class StorageBase(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class StorageCreate(StorageBase):
    company_idcompany: int


class StorageUpdate(StorageBase):
    pass


class Storage(StorageBase):
    idstorage: int
    company_idcompany: int
    model_config = ConfigDict(from_attributes=True)

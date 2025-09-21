from datetime import datetime
from pydantic import BaseModel, ConfigDict


class HistoryBase(BaseModel):
    user_iduser: int
    company_idcompany: int
    storage_idstorage: int
    item_iditem: int


class HistoryCreate(HistoryBase):
    time: datetime


class History(HistoryBase):
    time: datetime
    model_config = ConfigDict(from_attributes=True)

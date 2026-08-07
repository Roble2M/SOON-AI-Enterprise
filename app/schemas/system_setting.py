from pydantic import BaseModel
from pydantic import ConfigDict


class SystemSettingBase(BaseModel):
    key: str
    value: str


class SystemSettingCreate(SystemSettingBase):
    pass


class SystemSettingUpdate(BaseModel):
    value: str


class SystemSettingRead(SystemSettingBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True,
    )
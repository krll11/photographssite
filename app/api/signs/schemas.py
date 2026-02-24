from pydantic import BaseModel, ConfigDict


class SignsBase(BaseModel):
    name_of_sign: str
    description_of_sign: str
    price: float


class SignsCreate(SignsBase):
    pass


class Signs(SignsBase):
    model_config = ConfigDict(from_attributes=True)
    id: int

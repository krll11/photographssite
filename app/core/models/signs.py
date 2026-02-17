from sqlalchemy.orm import Mapped

from .base import Base


class Signs(Base):
    __tablename__ = "signs"

    name_of_sign: Mapped[str]
    description_of_sign: Mapped[str]
    price: Mapped[float]

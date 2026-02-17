from sqlalchemy.orm import Mapped

from .base import Base


class Signs(Base):
    name_of_sign: Mapped[str]
    description_of_sign: Mapped[str]
    price: Mapped[float]

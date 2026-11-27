from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, UUIDMixin


class Tipo(UUIDMixin, Base):
    __tablename__ = "tipo"

    nombre: Mapped[str] = mapped_column(String(50), unique=True)
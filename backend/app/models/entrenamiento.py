import uuid
from datetime import date, time

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin, UUIDMixin


class Entrenamiento(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "entrenamiento"

    fecha: Mapped[date]
    hora: Mapped[time]
    tipo_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tipo.id", ondelete="RESTRICT"), index=True)
import uuid
from datetime import date

from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin, UUIDMixin


class Meta(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "meta"

    fecha_inicio: Mapped[date]
    fecha_fin: Mapped[date]
    cantidad: Mapped[int]
    tipo_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tipo.id", ondelete="RESTRICT"), index=True)

    __table_args__ = (
        CheckConstraint("fecha_fin > fecha_inicio", name="ck_meta_fechas"),  # RN-03
        CheckConstraint("cantidad > 0", name="ck_meta_cantidad"),            # RN-05
    )
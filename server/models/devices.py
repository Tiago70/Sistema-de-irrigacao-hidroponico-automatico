from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from core.database import Base

class Devices(Base):
    __tablename__ = 'devices'

    id: Mapped[int] = mapped_column(primary_key=True)
    # o id do dispositivo deverá ser o mesmo armazenado no microcontrolador
    device_id: Mapped[str] = mapped_column(String(12), unique=True)
    is_active: Mapped[bool] = mapped_column(default=True)

    user_fk: Mapped[int | None] = mapped_column(
        ForeignKey('users.id', ondelete='SET NULL'), default=None
    )
    owner: Mapped["Users"] = relationship(back_populates="devices") # type: ignore
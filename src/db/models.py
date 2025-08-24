from typing import Annotated
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey, Integer, Text, text
import datetime 

class Base(DeclarativeBase):
    pass

intpk = Annotated[int, mapped_column(Integer, primary_key=True, autoincrement=True)]

created_atT = Annotated[datetime.datetime, mapped_column(
    server_default=text("TIMEZONE('utc', now())")
)]

updated_atT = Annotated[datetime.datetime, mapped_column(
    server_default=text("TIMEZONE('utc', now())"),
    onupdate=lambda: datetime.datetime.now(datetime.timezone.utc)
)]

class UserORM(Base):
    __tablename__ = 'users'
    
    id: Mapped[intpk]
    username: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    telegram_id: Mapped[int] = mapped_column(Integer, unique=True)
    created_at: Mapped[created_atT]
    updated_at: Mapped[updated_atT]

class ProtocolORM(Base):
    __tablename__ = 'protocol'

    id: Mapped[intpk] 
    protocol: Mapped[str] = mapped_column(Text)
    user_protocol_id: Mapped[int] = mapped_column(Integer)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))  # Исправлено на users
    created_at: Mapped[created_atT]
    updated_at: Mapped[updated_atT]

class SubscriptionORM(Base):
    __tablename__ = 'subscription'

    id: Mapped[intpk]
    type: Mapped[str] = mapped_column(Text, nullable=True)  # Добавлено из subscription/models.py
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))  # Исправлено на users
    start: Mapped[datetime.datetime]
    end: Mapped[datetime.datetime]
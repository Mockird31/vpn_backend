# from typing import Annotated
# from sqlalchemy.orm import Mapped, mapped_column
# from sqlalchemy import Integer, Text, text
# import datetime 
# from db.database import Base
        
# intpk = Annotated[int, mapped_column(Integer, primary_key=True, autoincrement=True)]

# created_atT = Annotated[datetime.datetime, mapped_column(
#     server_default=text("TIMEZONE('utc', now())")
# )]

# updated_atT = Annotated[datetime.datetime, mapped_column(
#     server_default=text("TIMEZONE('utc', now())"),
#     onupdate=lambda: datetime.datetime.now(datetime.timezone.utc)
# )]

# class UserORM(Base):
#     __tablename__ = 'users'
    
#     id: Mapped[intpk]
#     username: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
#     telegram_id: Mapped[int] = mapped_column(Integer, unique=True)
#     created_at: Mapped[created_atT]
#     updated_at: Mapped[updated_atT]

from db.models import UserORM

__all__ = ['UserORM']
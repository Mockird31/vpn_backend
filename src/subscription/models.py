# from typing import Annotated
# from sqlalchemy.orm import Mapped, mapped_column
# from sqlalchemy import ForeignKey, Integer, text, Text
# import datetime 
# from db.models import Base

# intpk = Annotated[int, mapped_column(Integer, primary_key=True, autoincrement=True)]

# created_atT = Annotated[datetime.datetime, mapped_column(
#     server_default=text("TIMEZONE('utc', now())")
# )]

# updated_atT = Annotated[datetime.datetime, mapped_column(
#     server_default=text("TIMEZONE('utc', now())"),
#     onupdate=lambda: datetime.datetime.now(datetime.timezone.utc)
# )]

# class SubscriptionORM(Base):
#     __tablename__ = 'subscription'

#     id: Mapped[intpk]
#     type: Mapped[str] = mapped_column(Text)
#     user_id: Mapped[int] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))
#     start: Mapped[datetime.datetime]
#     end: Mapped[datetime.datetime]
from db.models import SubscriptionORM

__all__ = ['SubscriptionORM']
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from .db_session import SqlAlchemyBase


class Users(SqlAlchemyBase):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True, nullable=False)
    username = Column(String)
    nickname = Column(String)
    avatar_url = Column(String)
    current_theme = Column(Integer, default=1)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

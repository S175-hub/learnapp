from sqlalchemy import Column, Integer, Date, ForeignKey
from .db_session import SqlAlchemyBase


class UserActivity(SqlAlchemyBase):
    __tablename__ = 'user_activity'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    date = Column(Date, nullable=False)

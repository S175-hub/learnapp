from sqlalchemy import Column, Integer, String
from .db_session import SqlAlchemyBase


class Themes(SqlAlchemyBase):
    __tablename__ = 'themes'
    id = Column(Integer, primary_key=True)
    theme_name = Column(String)

from sqlalchemy import Column, Integer, String, ForeignKey
from .db_session import SqlAlchemyBase


class Questions(SqlAlchemyBase):
    __tablename__ = 'questions'
    id = Column(Integer, primary_key=True)
    theme_id = Column(Integer, ForeignKey('themes.id'))
    question_text = Column(String)
    answer_count = Column(Integer, default=4)
    points = Column(Integer)

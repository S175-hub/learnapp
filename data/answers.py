from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from .db_session import SqlAlchemyBase


class Answers(SqlAlchemyBase):
    __tablename__ = 'answers'
    id = Column(Integer, primary_key=True)
    question_id = Column(Integer, ForeignKey('questions.id'))
    answer_text = Column(String)
    is_correct = Column(Boolean)

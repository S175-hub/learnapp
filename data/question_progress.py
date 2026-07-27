from sqlalchemy import Column, Integer, Float, Boolean, ForeignKey
from .db_session import SqlAlchemyBase


class QuestionProgress(SqlAlchemyBase):
    __tablename__ = 'question_progress'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    question_id = Column(Integer, ForeignKey('questions.id'))
    attempts = Column(Integer, default=0)
    solved = Column(Boolean, default=False)
    score = Column(Float, default=0)

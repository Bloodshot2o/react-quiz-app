from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Question(Base):
    __tablename__ = 'questions'

    id = Column(Integer, primary_key=True)
    text = Column(String, nullable=False)
    options = relationship('Option', backref='question', cascade="all, delete-orphan")
    correct_option_id = Column(Integer, nullable=False)


class Option(Base):
    __tablename__ = 'options'

    id = Column(Integer, primary_key=True)
    text = Column(String, nullable=False)
    question_id = Column(Integer, ForeignKey('questions.id'))

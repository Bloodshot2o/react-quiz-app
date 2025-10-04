from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Question, Option

# Setup database
engine = create_engine('sqlite:///database.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# Clear old data
session.query(Option).delete()
session.query(Question).delete()

def add_question(text, options, correct_index):
    q = Question(text=text)
    session.add(q)
    session.flush()
    option_objects = []
    for opt in options:
        option_objects.append(Option(text=opt, question=q))
    session.add_all(option_objects)
    session.flush()
    q.correct_option_id = option_objects[correct_index].id
    return q

# === REAL QUIZ QUESTIONS ===

questions = [
    (
        "Which planet is known as the Red Planet?",
        ["Venus", "Earth", "Mars", "Jupiter"],
        2
    ),
    (
        "Who developed the theory of relativity?",
        ["Isaac Newton", "Albert Einstein", "Galileo Galilei", "Niels Bohr"],
        1
    ),
    (
        "What is the capital city of Japan?",
        ["Kyoto", "Osaka", "Tokyo", "Nagoya"],
        2
    ),
    (
        "Which gas do plants absorb during photosynthesis?",
        ["Carbon dioxide", "Oxygen", "Nitrogen", "Hydrogen"],
        0
    ),
    (
        "Who is known as the Father of Computers?",
        ["Alan Turing", "Charles Babbage", "Bill Gates", "John von Neumann"],
        1
    ),
    (
        "Which element has the chemical symbol 'O'?",
        ["Gold", "Oxygen", "Osmium", "Oxide"],
        1
    ),
    (
        "In which year did World War II end?",
        ["1942", "1945", "1939", "1950"],
        1
    ),
    (
        "What is the largest ocean on Earth?",
        ["Indian Ocean", "Atlantic Ocean", "Arctic Ocean", "Pacific Ocean"],
        3
    ),
    (
        "Which programming language is primarily used for Android app development?",
        ["Python", "Kotlin", "Swift", "C#"],
        1
    ),
    (
        "Which organ in the human body is responsible for pumping blood?",
        ["Brain", "Liver", "Heart", "Kidney"],
        2
    ),
]

# Insert questions into DB
for text, options, correct_index in questions:
    add_question(text, options, correct_index)

session.commit()
session.close()

print("✅ Database seeded with 10 real quiz questions!")

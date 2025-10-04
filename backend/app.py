from flask import Flask, jsonify, request
from flask_cors import CORS
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Question, Option

app = Flask(__name__)
CORS(app)

# Database setup
engine = create_engine('sqlite:///database.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)   # <-- define Session first!

# --- Seed sample data if empty (for development/testing only) ---
session = Session()
try:
    if session.query(Question).count() == 0:
        # Question 1
        q1 = Question(text="What is 2 + 2?")
        o1 = Option(text="4", question=q1)
        o2 = Option(text="3", question=q1)
        o3 = Option(text="5", question=q1)

        # Question 2
        q2 = Question(text="Capital of France?")
        o4 = Option(text="Paris", question=q2)
        o5 = Option(text="London", question=q2)
        o6 = Option(text="Berlin", question=q2)

        # Add and flush so IDs are generated
        session.add_all([q1, o1, o2, o3, q2, o4, o5, o6])
        session.flush()

        # Mark correct answers
        q1.correct_option_id = o1.id   # "4" is correct
        q2.correct_option_id = o4.id   # "Paris" is correct

        session.commit()
finally:
    session.close()
# --- end seed ---

@app.route('/')
def index():
    return "Quiz App API is running. Use `/api/questions` to get questions."


@app.route('/api/questions', methods=['GET'])
def get_questions():
    session = Session()
    questions = session.query(Question).all()
    result = []
    for q in questions:
        result.append({
            'id': q.id,
            'text': q.text,
            'options': [{'id': o.id, 'text': o.text} for o in q.options],
            'correct_option_id': q.correct_option_id   # ✅ Added this line
        })
    session.close()
    return jsonify(result)


@app.route('/api/submit', methods=['POST'])
def submit():
    data = request.json
    user_answers = data.get('answers', [])  # [{question_id, selected_option_id}]
    session = Session()

    score = 0
    results = []
    for ans in user_answers:
        q = session.query(Question).filter_by(id=ans['question_id']).first()
        correct = (q.correct_option_id == ans['selected_option_id'])
        results.append({
            'question_id': q.id,
            'correct': correct,
            'correct_option_id': q.correct_option_id
        })
        if correct:
            score += 1
    session.close()

    return jsonify({'score': score, 'results': results})

if __name__ == "__main__":
    app.run(debug=True, port=5000)

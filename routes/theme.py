import random
from flask import Blueprint, render_template, redirect, url_for
from data.db_session import create_session
from data.question_progress import QuestionProgress
from data.questions import Questions
from data.answers import Answers

theme_bp = Blueprint('theme', __name__)


@theme_bp.route('/theme/<int:theme_id>')
def theme(theme_id):
    db_sess = create_session()
    all_questions = db_sess.query(Questions).filter_by(theme_id=theme_id).all()
    questions = []

    for question in all_questions:
        answers = db_sess.query(Answers).filter_by(question_id=question.id).all()
        if answers:
            correct_answers = [answer for answer in answers if answer.is_correct]
            wrong_answers = [answer for answer in answers if not answer.is_correct]

            if correct_answers and wrong_answers:
                question.answers = [random.choice(correct_answers),
                                    *random.sample(wrong_answers, min(question.answer_count - 1, len(wrong_answers)))]
                random.shuffle(question.answers)

                questions.append(question)

    random.shuffle(questions)

    db_sess.close()

    return render_template('theme.html', questions=questions)


@theme_bp.route('/theme/<int:theme_id>/restart', methods=['POST'])
def restart(theme_id):
    db_sess = create_session()

    question_ids = db_sess.query(Questions.id).filter_by(theme_id=theme_id)
    db_sess.query(QuestionProgress).filter(QuestionProgress.user_id == 1,
                                           QuestionProgress.question_id.in_(question_ids)).delete(synchronize_session=False)

    db_sess.commit()
    db_sess.close()

    return redirect(url_for('theme.theme', theme_id=theme_id))

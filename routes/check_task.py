import random
from datetime import datetime
from zoneinfo import ZoneInfo
from flask import Blueprint, render_template
from content.phrases import CORRECT_PHRASES, WRONG_PHRASES
from data.user_activity import UserActivity
from data.db_session import create_session
from data.answers import Answers
from data.question_progress import QuestionProgress
from data.questions import Questions

MOSCOW_TZ = ZoneInfo("Europe/Moscow")

task_bp = Blueprint('task', __name__)


@task_bp.route('/task/<int:question_id>/<int:answer_id>/check', methods=['POST'])
def check(question_id, answer_id):
    db_sess = create_session()
    add_activity(db_sess, 1)

    answer = db_sess.query(Answers).filter_by(id=answer_id).first()
    progress = db_sess.query(QuestionProgress).filter_by(user_id=1, question_id=question_id).first()
    if not progress:
        progress = QuestionProgress(user_id=1, question_id=question_id)
        db_sess.add(progress)
        db_sess.flush()
    progress.attempts += 1

    result = answer.is_correct
    if result and not progress.solved:
        progress.solved = True
        question = db_sess.query(Questions).filter_by(id=question_id).first()
        progress.score = max(question.points / question.answer_count,
                             question.points * (
                                     (question.answer_count - progress.attempts + 1) / question.answer_count))

    db_sess.commit()
    db_sess.close()

    message = random.choice(CORRECT_PHRASES if result else WRONG_PHRASES)

    return render_template('task_result.html', result=result, message=message)


def add_activity(db_sess, user_id):
    today = datetime.now(MOSCOW_TZ).date()
    activity = db_sess.query(UserActivity).filter_by(user_id=user_id, date=today).first()
    if not activity:
        db_sess.add(UserActivity(user_id=user_id, date=today))

from flask import Blueprint, jsonify, render_template
from data import db_session
from sqlalchemy import func
from data.db_session import create_session
from data.users import Users
from data.question_progress import QuestionProgress

rating_bp = Blueprint('rating', __name__)


@rating_bp.route('/rating')
def rating():
    db_sess = create_session()
    users = db_sess.query(Users).all()
    for user in users:
         user.points = db_sess.query(func.sum(QuestionProgress.score)).filter_by(user_id=user.id).scalar() or 0
    db_sess.close()
    return render_template('rating.html', users=users)

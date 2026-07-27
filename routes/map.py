from flask import Blueprint, render_template

from data.question_progress import QuestionProgress
from data.themes import Themes
from data.questions import Questions

from data.db_session import create_session

map_bp = Blueprint('map', __name__)


@map_bp.route('/map')
def map_():
    db_sess = create_session()

    themes = db_sess.query(Themes).order_by(Themes.id).all()
    for theme in themes:
        questions = db_sess.query(Questions).filter_by(theme_id=theme.id).all()
        question_ids = [q.id for q in questions]
        progresses = db_sess.query(QuestionProgress).filter(
            QuestionProgress.user_id == 1, QuestionProgress.question_id.in_(question_ids)).all()
        current_score = sum(p.score for p in progresses)
        max_score = sum(q.points for q in questions)

        percent = round(current_score / max_score * 100) if max_score else 0
        theme.theme_progress = percent

    db_sess.close()
    return render_template('map.html', themes=themes)

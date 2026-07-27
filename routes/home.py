from datetime import date, timedelta
from flask import Blueprint, jsonify, render_template
from sqlalchemy import func
from data.db_session import create_session
from data.question_progress import QuestionProgress
from data.user_activity import UserActivity
from data.users import Users

home_bp = Blueprint('home', __name__)

WEEKDAY_NAMES = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
MONTH_NAMES = ['Янв', 'Февр', 'Март', 'Апр', 'Май', 'Июнь',
               'Июль', 'Авг', 'Сент', 'Окт', 'Нояб', 'Дек']


@home_bp.route('/home')
def home():
    db_sess = create_session()
    users = db_sess.query(Users).all()
    for user in users:
        user.points = (db_sess.query(func.sum(QuestionProgress.score)).filter_by(user_id=user.id).scalar() or 0)

    user = db_sess.query(Users).filter_by(id=1).first()
    user.place = len(set(user_.points for user_ in users if user_.points > user.points)) + 1

    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_dates = [week_start + timedelta(days=i) for i in range(7)]

    week_rows = db_sess.query(UserActivity.date).filter(
        UserActivity.user_id == user.id, UserActivity.date >= week_dates[0], UserActivity.date <= week_dates[-1]
    ).all()
    week_activity_dates = {row.date for row in week_rows}

    week_days = [
        {
            'weekday': WEEKDAY_NAMES[i],
            'day_num': d.day,
            'month': MONTH_NAMES[d.month - 1],
            'is_active': d in week_activity_dates,
            'is_today': d == today,
        }
        for i, d in enumerate(week_dates)
    ]

    all_rows = db_sess.query(UserActivity.date).filter_by(user_id=user.id).all()
    all_activity_dates = {row.date for row in all_rows}
    streak = 0
    cursor = today
    while cursor in all_activity_dates:
        streak += 1
        cursor -= timedelta(days=1)

    db_sess.close()
    return render_template('home.html', user=user, week_days=week_days, streak=streak)

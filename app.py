import os
from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, request
from data import db_session
from routes.check_task import task_bp
from routes.home import home_bp
from routes.map import map_bp
from routes.rating import rating_bp
from routes.theme import theme, theme_bp

load_dotenv()


def create_app():
    app = Flask(__name__)
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DB_PATH = os.path.join(BASE_DIR, 'data', 'database.db')
    db_session.global_init(DB_PATH)
    return app


app = create_app()
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

app.register_blueprint(home_bp)
app.register_blueprint(rating_bp)
app.register_blueprint(map_bp)
app.register_blueprint(theme_bp)
app.register_blueprint(task_bp)


@app.route('/')
def index():
    return redirect(url_for('home.home'))


# @app.errorhandler(404)
# def page_not_found(e):
#     return render_template('404.html'), 404
#
#
# @app.errorhandler(403)
# def page_not_found(e):
#     return render_template('403.html'), 403


if __name__ == "__main__":
    app.run(host='0.0.0.0')

from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Game

main = Blueprint('main', __name__)
@main.route('/')
def index():
    games = Game.query.all()
    return render_template('index.html', games=games)
@main.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():
    if request.method == 'POST':
        name = request.form['name']
        genre = request.form['genre']
        platform = request.form['platform']
        description = request.form['description']

        game = Game(
            name=name,
            genre=genre,
            platform=platform,
            description=description
        )
        db.session.add(game)
        db.session.commit()
        return redirect(url_for('main.index'))
    return render_template('cadastrar.html')


from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Game

main = Blueprint('main', __name__)


@main.route('/')
def index():
    games = Game.query.all()

    # Estatísticas do Dashboard
    total_games = Game.query.count()

    want_to_play = Game.query.filter_by(
        status='Quero jogar'
    ).count()

    playing = Game.query.filter_by(
        status='Jogando'
    ).count()

    completed = Game.query.filter_by(
        status='Concluído'
    ).count()

    return render_template(
        'index.html',
        games=games,
        total_games=total_games,
        want_to_play=want_to_play,
        playing=playing,
        completed=completed
    )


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


@main.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    game = Game.query.get_or_404(id)

    if request.method == 'POST':
        game.name = request.form['name']
        game.genre = request.form['genre']
        game.platform = request.form['platform']
        game.description = request.form['description']

        db.session.commit()

        return redirect(url_for('main.index'))

    return render_template('editar.html', game=game)


@main.route('/excluir/<int:id>', methods=['POST'])
def excluir(id):
    game = Game.query.get_or_404(id)

    db.session.delete(game)
    db.session.commit()

    return redirect(url_for('main.index'))


@main.route('/status/<int:id>', methods=['POST'])
def alterar_status(id):
    game = Game.query.get_or_404(id)

    novo_status = request.form['status']

    status_validos = [
        'Quero jogar',
        'Jogando',
        'Concluído'
    ]

    if novo_status in status_validos:
        game.status = novo_status
        db.session.commit()

    return redirect(url_for('main.index'))

from app import db


class Game(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)
    genre = db.Column(db.String(50), nullable=False)
    platform = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=True)

    status = db.Column(
        db.String(30),
        default='Quero jogar'
    )

    def __repr__(self):
        return f'<Game {self.name}>'
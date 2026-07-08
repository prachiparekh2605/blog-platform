from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    login_manager.login_view = "auth.login"
    from app.models.user import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    # Import models
    from app.models.user import User
    from app.models.post import Post
    from app.models.comment import Comment

    # Import blueprints
    from app.routes.auth import auth
    from app.routes.blog import blog
    from app.routes.comments import comments

    app.register_blueprint(auth)
    app.register_blueprint(blog)
    app.register_blueprint(comments)

    return app
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config.from_object("config")
    # Evita servir templates viejos cuando debug está off
    app.config["TEMPLATES_AUTO_RELOAD"] = True
    app.jinja_env.auto_reload = True

    # Crea tablas en el primer boot (útil en Render con SQLite / Postgres limpio)
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "admin.login"

    from .routes import main
    from .admin_routes import admin
    app.register_blueprint(main)
    app.register_blueprint(admin, url_prefix="/admin")

    with app.app_context():
        from .models import AdminUser, ContactMessage  # noqa: F401

        db.create_all()

        @login_manager.user_loader
        def load_user(user_id):
            return AdminUser.query.get(int(user_id))

    return app

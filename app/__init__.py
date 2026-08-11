import os

from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect, CSRFError
from werkzeug.middleware.proxy_fix import ProxyFix

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()
csrf = CSRFProtect()


def create_app():
    # Carga .env en local si existe (en Render usan el dashboard)
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    os.environ.setdefault("FLASK_APP", "run.py")

    app = Flask(__name__)
    app.config.from_object("config")
    app.config["TEMPLATES_AUTO_RELOAD"] = True
    app.jinja_env.auto_reload = True

    # HTTPS detrás de Render / reverse proxy
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "admin.login"
    csrf.init_app(app)

    from .routes import main
    from .admin_routes import admin
    app.register_blueprint(main)
    app.register_blueprint(admin, url_prefix="/admin")

    @app.errorhandler(CSRFError)
    def handle_csrf_error(e):
        flash("⚠️ Sesión expirada o token de seguridad inválido. Intenta de nuevo.", "danger")
        target = request.referrer or url_for("main.index")
        return redirect(target)

    @app.errorhandler(400)
    def bad_request(e):
        return render_template(
            "errors/error.html",
            code=400,
            title="Solicitud inválida",
            message="Zentrik no pudo procesar esa petición. Revisa el formulario o vuelve a intentar.",
        ), 400

    @app.errorhandler(404)
    def not_found(e):
        return render_template(
            "errors/error.html",
            code=404,
            title="Ruta no encontrada",
            message="Este endpoint no existe. El robot buscó en todos los nodos… y no hay nada aquí.",
        ), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template(
            "errors/error.html",
            code=500,
            title="El servidor se saturó",
            message="Algo falló en nuestro lado. Zentrik está reiniciando el nodo. Prueba de nuevo en un momento.",
        ), 500

    with app.app_context():
        from .models import AdminUser, ContactMessage  # noqa: F401

        # Bootstrap local / primer arranque. En deploy usar: flask db upgrade
        if os.environ.get("SKIP_DB_CREATE_ALL", "").lower() not in ("1", "true", "yes"):
            db.create_all()

        @login_manager.user_loader
        def load_user(user_id):
            return AdminUser.query.get(int(user_id))

    return app

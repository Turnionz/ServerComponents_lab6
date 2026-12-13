import os

from flask import Flask
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from telemetry import init_telemetry

from app.extensions import db, migrate

_SQLALCHEMY_INSTRUMENTED = False


def create_app(test_config=None):
    global _SQLALCHEMY_INSTRUMENTED
    init_telemetry("expense-service")

    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", "sqlite:///expense.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["PROPAGATE_EXCEPTIONS"] = True

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    migrate.init_app(app, db)

    from app import models  # noqa: F401
    from app.rpc.routes import rpc_bp
    from app.views.account import account_bp
    from app.views.category import category_bp
    from app.views.record import record_bp

    app.register_blueprint(category_bp)
    app.register_blueprint(account_bp)
    app.register_blueprint(record_bp)
    app.register_blueprint(rpc_bp)

    FlaskInstrumentor().instrument_app(app)
    with app.app_context():
        if not _SQLALCHEMY_INSTRUMENTED:
            SQLAlchemyInstrumentor().instrument(engine=db.engine)
            _SQLALCHEMY_INSTRUMENTED = True

    return app

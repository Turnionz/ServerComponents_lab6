import os

import pytest
from app import create_app
from app.extensions import db


def pytest_configure(config):
    os.environ["OTEL_ENABLED"] = "false"


@pytest.fixture
def app():
    application = create_app()
    application.config["TESTING"] = True
    application.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with application.app_context():
        db.create_all()
        yield application
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()

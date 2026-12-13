from unittest.mock import patch

import pytest
from app import create_app
from app.extensions import db


@pytest.fixture
def app():
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def mock_grpc_valid_user():
    with (
        patch(
            "app.views.record.verify_user_via_grpc", return_value=(True, "1", ["user"])
        ),
        patch(
            "app.rpc.routes.verify_user_via_grpc", return_value=(True, "1", ["user"])
        ),
    ):
        yield

import pytest
from controllers.users_controller import UsersController


@pytest.fixture(scope="session")
def users_api():
    return UsersController()
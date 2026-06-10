import pytest
from faker import Faker

fake = Faker()


class TestUsersAPI:

    # ✅ Positive Test — GET user returns 200 with valid body
    def test_get_user_success(self, users_api):
        response = users_api.get_user(user_id=2)

        assert response.status_code == 200
        body = response.json()
        assert "data" in body
        assert body["data"]["id"] == 2
        assert "@" in body["data"]["email"]

    # ❌ Negative Test — GET non-existent user returns 404
    def test_get_user_not_found(self, users_api):
        response = users_api.get_user(user_id=9999)

        assert response.status_code == 404
        assert response.json() == {}

    # 🔄 Data-Driven Test — POST create user with multiple roles
    @pytest.mark.parametrize("name, job", [
        ("Alice", "Engineer"),
        ("Bob", "Designer"),
        ("Charlie", "Manager"),
    ])
    def test_create_user(self, users_api, name, job):
        response = users_api.create_user(name=name, job=job)

        assert response.status_code == 201
        body = response.json()
        assert body["name"] == name
        assert body["job"] == job
        assert "id" in body
        assert "createdAt" in body
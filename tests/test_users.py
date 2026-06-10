import pytest

class TestUsersAPI:

    def test_get_user_success(self, users_api):
        response = users_api.get_user(user_id=1)
        assert response.status_code == 200
        body = response.json()
        assert body["id"] == 1
        assert "name" in body
        assert "email" in body

    def test_get_user_not_found(self, users_api):
        response = users_api.get_user(user_id=9999)
        assert response.status_code == 404

    @pytest.mark.parametrize("name, job", [("Alice", "Engineer"),("Bob", "Designer"),("Charlie", "Manager")])
    def test_create_user(self, users_api, name, job):
        response = users_api.create_user(name=name, job=job)
        assert response.status_code == 201
        body = response.json()
        assert body["name"] == name
        assert "id" in body

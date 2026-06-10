from clients.base_client import BaseClient


class UsersController(BaseClient):
    ENDPOINT = "/users"

    def get_all_users(self, page=1):
        return self.get(self.ENDPOINT, params={"page": page})

    def get_user(self, user_id):
        return self.get(f"{self.ENDPOINT}/{user_id}")

    def create_user(self, name, job):
        return self.post(self.ENDPOINT, payload={"name": name, "job": job})

    def update_user(self, user_id, name, job):
        return self.put(f"{self.ENDPOINT}/{user_id}", payload={"name": name, "job": job})

    def delete_user(self, user_id):
        return self.delete(f"{self.ENDPOINT}/{user_id}")
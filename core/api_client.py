import requests

class APIClient:
    def __init__(self, base_url, token=None):
        self.base_url = base_url
        self.token = token

    def headers(self):
        if self.token:
            return {"Authorization": f"Bearer {self.token}"}
        return {}

    def get(self, endpoint):
        return requests.get(self.base_url + endpoint, headers=self.headers())

    def post(self, endpoint, data=None, auth=None):
        return requests.post(self.base_url + endpoint, json=data, auth=auth)

    def put(self, endpoint, data=None):
        return requests.put(self.base_url + endpoint, json=data, headers=self.headers())
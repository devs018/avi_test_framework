import yaml
import threading
from core.api_client import APIClient
from core.executor import TestExecutor
from core.mocks import mock_ssh, mock_rdp
from requests.auth import HTTPBasicAuth

def load_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)

auth = load_yaml("config/auth.yaml")
endpoints = load_yaml("config/endpoints.yaml")
tests = load_yaml("config/testcases.yaml")

client = APIClient(auth["base_url"])

# Register user
client.post(endpoints["register"], {
    "username": auth["username"],
    "password": auth["password"]
})

# Login
login_resp = client.post(
    endpoints["login"],
    auth=HTTPBasicAuth(auth["username"], auth["password"])
)

token = login_resp.json()["token"]
client.token = token

executor = TestExecutor(client)

def run_test(testcase):
    mock_ssh("10.0.0.1")
    mock_rdp("10.0.0.2")
    executor.execute(testcase)

threads = []
for tc in tests["testcases"]:
    t = threading.Thread(target=run_test, args=(tc,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
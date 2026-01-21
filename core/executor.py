from core.validator import validate_enabled

class TestExecutor:
    def __init__(self, api_client):
        self.api = api_client

    def pre_fetch(self):
        resp = self.api.get("/api/virtualservice")
        data = resp.json()
        print(f"Pre-Fetch: Found {len(data.get('results', []))} Virtual Services")
        return data.get("results", [])

    def find_vs(self, vs_list, name):
        for vs in vs_list:
            if vs.get("name") == name:
                return vs
        raise Exception("Target Virtual Service not found")

    def execute(self, testcase):
        vs_list = self.pre_fetch()
        target = self.find_vs(vs_list, testcase["target_vs_name"])
        uuid = target["uuid"]

        print("Pre-Validation...")
        validate_enabled(target, True)

        print("Triggering Disable...")
        self.api.put(f"/api/virtualservice/{uuid}", testcase["action"])

        print("Post-Validation...")
        updated = self.api.get(f"/api/virtualservice/{uuid}").json()
        validate_enabled(updated, False)

        print("Testcase Passed ✅")
import requests

class ImportAPI:
    def __init__(self, base_url, token):
        self.url = f"{base_url}/import"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }

    def import_person(self, person_id):
        body = [{"personId": person_id}]
        response = requests.post(self.url, json=body, headers=self.headers)
        return response

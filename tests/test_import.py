import pytest
from pages.import_api import ImportAPI

def test_import_happy_path(base_url, token, person_id):
    api = ImportAPI(base_url, token)
    response = api.import_person(person_id)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 200
    assert "success" in response.text.lower()

import pytest
from pages.import_api import ImportAPI

@pytest.mark.parametrize("invalid_person_id", [None, "", "abc", -1])
def test_import_sad_path_invalid_id(base_url, token, invalid_person_id):
    api = ImportAPI(base_url, token)
    response = api.import_person(invalid_person_id)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code != 200

import pytest

@pytest.fixture(scope="session")
def base_url():
    return "https://api.test.worldsys.ar"

@pytest.fixture(scope="session")
def token():
    return "xxx" 

@pytest.fixture
def person_id():
    return 111

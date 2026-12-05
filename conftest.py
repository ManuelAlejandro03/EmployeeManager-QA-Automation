import pytest
import requests


@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()
    session.headers.update({
        "Accept": "application/json"
    })

    yield session

    session.close()


@pytest.fixture(scope="session")
def base_url():
    return "http://localhost:5164"


@pytest.fixture(scope="session")
def ui_base_url():
    return "http://localhost:4200"
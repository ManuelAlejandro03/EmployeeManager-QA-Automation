import pytest

def test_get_all_departments_returns_200(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Departamento/GetAll"
    )

    assert response.status_code == 200

def test_get_all_departments_returns_valid_data(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Departamento/GetAll"
    )

    departments = response.json()

    assert isinstance(departments, list)

def test_departments_have_required_fields(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Departamento/GetAll"
    )

    departments = response.json()

    for department in departments:
        assert "id" in department
        assert "nombre" in department

def test_departments_have_valid_data_types(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Departamento/GetAll"
    )

    departments = response.json()

    for department in departments:
        assert isinstance(department["id"], int)
        assert isinstance(department["nombre"], str)

@pytest.mark.parametrize("department_id", [1, 2, 3, 4, 5])
def test_get_department_by_id(department_id, api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Departamento/GetAll"
    )

    departments = response.json()

    department_ids = [department["id"] for department in departments]

    assert department_id in department_ids

def test_get_all_departments_returns_json_content_type(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Departamento/GetAll"
    )

    assert "application/json" in response.headers["Content-Type"]
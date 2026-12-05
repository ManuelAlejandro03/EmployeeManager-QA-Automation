def test_get_all_employees_returns_200(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Empleado/getAll"
    )

    assert response.status_code == 200

def test_get_all_employees_returns_valid_data(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Empleado/getAll"
    )

    employees = response.json()

    print(employees)

    assert isinstance(employees, list)

def test_employees_have_required_fields(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Empleado/getAll"
    )

    employees = response.json()

    required_fields = [
        "id",
        "nombreCompleto",
        "correo",
        "salario",
        "imagenUrl",
        "nombreDepartamento",
        "departamentoId"
    ]

    for employee in employees:
        for field in required_fields:
            assert field in employee

def test_employees_have_valid_emails(api_session, base_url):
    response = api_session.get(
        f"{base_url}/api/Empleado/getAll"
    )

    employees = response.json()

    for employee in employees:
        email = employee["correo"]

        assert "@" in email
        assert "." in email.split("@")[1]
        assert not email.split("@")[1].startswith(".")
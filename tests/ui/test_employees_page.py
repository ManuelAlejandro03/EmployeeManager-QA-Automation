from playwright.sync_api import expect

def test_employees_page_loads(page, ui_base_url):
    page.goto(ui_base_url)

    page.get_by_role(
        "heading",
        name="Lista de empleados"
    ).wait_for()

    assert page.get_by_role(
        "heading",
        name="Lista de empleados"
    ).is_visible()

    assert page.get_by_role(
        "button",
        name="Nuevo Empleado"
    ).is_visible()

    assert page.get_by_text("Nombre Completo").is_visible()
    assert page.get_by_role("columnheader", name="Correo").is_visible()
    assert page.get_by_text("Salario").is_visible()
    assert page.get_by_text("Departamento").is_visible()

def test_employee_filter(page, ui_base_url):
    page.goto(ui_base_url)

    search = page.get_by_role("textbox", name="Filtro")

    # Esperar a que los empleados carguen
    expect(
        page.get_by_role("cell", name="Pedro Gonzales", exact=True)
    ).to_be_visible()

    # Buscar un empleado
    search.fill("Pedro Gonzales")

    # Verificar que el empleado aparece en los resultados
    expect(
        page.get_by_role("cell", name="Pedro Gonzales", exact=True)
    ).to_be_visible()

def test_employee_filter_no_results(page, ui_base_url):
    page.goto(ui_base_url)

    search = page.get_by_role("textbox", name="Filtro")
    search.click()
    search.press_sequentially("EmpleadoInexistente123")

    expect(
        page.get_by_text(
            'No data matching the filter "EmpleadoInexistente123"'
        )
    ).to_be_visible()

def test_new_employee_modal_opens(page, ui_base_url):
    page.goto(ui_base_url)

    page.get_by_role(
        "button",
        name="Nuevo Empleado"
    ).click()

    expect(
    page.get_by_role("strong")
    ).to_be_visible()
    
    expect(
        page.get_by_label("Nombre Completo")
    ).to_be_visible()

    expect(
        page.get_by_label("Correo")
    ).to_be_visible()

    expect(
        page.get_by_label("Salario")
    ).to_be_visible()

    page.get_by_label("Departamentos").click()

    expect(
    page.get_by_role(
        "option",
        name="Tecnología y Sistemas"
    )
    ).to_be_visible()

    page.get_by_role(
    "option",
    name="Tecnología y Sistemas"
    ).click()

    expect(
    page.get_by_role("combobox", name="Departamentos")
    ).to_contain_text("Tecnología y Sistemas")

    page.get_by_label("Nombre Completo").fill("QA Automation Test")

    expect(
    page.get_by_label("Nombre Completo")
    ).to_have_value("QA Automation Test")

    page.get_by_label("Correo").fill("qa.automation@test.com")
    expect(
    page.get_by_label("Correo")
    ).to_have_value("qa.automation@test.com")

    page.get_by_label("Salario").fill("45000")

    expect(
    page.get_by_label("Salario")
    ).to_have_value("45000")

    expect(
    page.get_by_role("button", name="Guarda")
    ).to_be_visible()

    expect(
    page.get_by_role("button", name="Guarda")
    ).to_be_enabled()

    page.get_by_role("button", name="Guarda").click()

    expect(
    page.get_by_role(
        "cell",
        name="QA Automation Test",
        exact=True
    )
    ).to_be_visible()
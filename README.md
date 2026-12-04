EmployeeManager - QA Automation

Proyecto de automatización de pruebas de software enfocado en validar una API REST desarrollada con ASP.NET Core.

El objetivo es comprobar el comportamiento de los endpoints, validar las respuestas HTTP, verificar la estructura de los datos y detectar posibles defectos mediante pruebas automatizadas.

Tecnologías utilizadas

Python

Pytest

Requests

ASP.NET Core Web API

SQL Server

Git y GitHub

Tipos de pruebas

Pruebas de endpoints HTTP.

Validación de códigos de estado.

Validación de respuestas JSON.

Verificación de campos obligatorios.

Validación de tipos de datos.

Pruebas parametrizadas.

Validación de datos de empleados.

Reportes de defectos (Bug Reports).

Estructura del proyecto

EmployeeManager-QA-Automation/
│
├── tests/
│ ├── test_departments.py
│ └── test_employees.py
│
├── bug-reports/
│ └── BUG-001-invalid-email.md
│
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md

Instalación

Clonar el repositorio:

git clone URL_DEL_REPOSITORIO
cd EmployeeManager-QA-Automation

Crear y activar un entorno virtual:

python -m venv venv

Windows PowerShell:

.\venv\Scripts\Activate.ps1

Instalar dependencias:

pip install -r requirements.txt

Configuración

La API EmployeeManager debe estar ejecutándose localmente en:

http://localhost:5164

La URL base está configurada en conftest.py.

Ejecución de pruebas

Ejecutar todas las pruebas:

pytest -v

Ejecutar las pruebas de empleados:

pytest -v tests/test_employees.py

Ejecutar las pruebas de departamentos:

pytest -v tests/test_departments.py

Reportes de defectos

Los defectos encontrados durante las pruebas se documentan en la carpeta bug-reports/.

BUG-001: Correo electrónico inválido

Se detectó un empleado cuya respuesta contiene un correo electrónico con formato inválido:

fernando@.com

La prueba automatizada permite identificar este problema durante la validación de los datos devueltos por la API.

Objetivos de aprendizaje

Diseñar y ejecutar pruebas automatizadas de API.

Aplicar fixtures y parametrización con Pytest.

Validar respuestas y datos JSON.

Identificar, reproducir y documentar defectos.

Organizar un proyecto de QA Automation utilizando Git.

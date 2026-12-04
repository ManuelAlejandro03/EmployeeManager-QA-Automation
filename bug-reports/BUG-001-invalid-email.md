# BUG-001: La API devuelve empleados con correos electrónicos inválidos

- **Estado:** Abierto
- **Severidad:** Media (propuesta)
- **Prioridad:** Media (propuesta)
- **Módulo:** Empleados
- **Método:** GET
- **Endpoint:** `/api/Empleado/getAll`

## Descripción
La API devuelve un empleado cuyo correo electrónico no cumple con el formato esperado.

## Datos del registro
- **Empleado ID:** 9
- **Nombre:** Fernando Frank
- **Correo:** `fernando@.com`

## Pasos para reproducir
1. Ejecutar el backend de EmployeeManager.
2. Realizar una petición GET a `/api/Empleado/getAll`.
3. Inspeccionar el campo `correo` del empleado con ID 9.

## Resultado actual
La API devuelve el correo `fernando@.com`.

## Resultado esperado
El sistema debe validar el formato del correo electrónico antes de permitir registrar un empleado y evitar que se almacenen direcciones inválidas.

## Evidencia
Prueba automatizada: `test_employees_have_valid_emails`.

Resultado: **FAILED**.

Error: el dominio del correo comienza con un punto.

## Observaciones
Se confirmó la existencia de un dato inválido en la respuesta de la API. Está pendiente probar el endpoint de creación para determinar si también existe un defecto en la validación de entrada.
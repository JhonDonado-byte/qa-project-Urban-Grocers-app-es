# Urban Grocers | API Test Automation

Proyecto académico de Jhon Manuel Donado Rojas — TripleTen, Sprint 8.

## Objetivo
Validar la creación de kits de productos mediante solicitudes HTTP autenticadas y comprobar las reglas del campo name.

## Stack
Python, pytest, Requests, Git y GitHub.

## Cobertura
| Escenario | HTTP esperado |
|---|---|
| 1 carácter | 201 |
| 511 caracteres | 201 |
| Cadena vacía | 400 |
| 512 caracteres | 400 |
| Caracteres especiales | 201 |
| Espacios | 201 |
| Números como texto | 201 |
| Campo ausente | 400 |
| Número como tipo de dato | 400 |

## Estructura
- configuration.py: configuración del servicio.
- data.py: datos de prueba.
- sender_stand_request.py: solicitudes HTTP.
- create_kit_name_kit_test.py: nueve casos automatizados.

## Ejecución
Configurar una URL vigente del entorno autorizado en configuration.py.
```bash
python -m pip install pytest requests
python -m pytest create_kit_name_kit_test.py -v
```

## Estado y limitaciones
La suite existe en el repositorio; no se ha ejecutado durante esta revisión. Los códigos de la tabla son resultados esperados, no observados. Antes de publicar, revisar los datos de configuración y retirar los mensajes de depuración que imprimen respuestas de autenticación.

[LinkedIn](https://www.linkedin.com/in/jhondonado/)

## Configuración actualizada
Configurar `URBAN_GROCERS_URL` con la URL base del servidor de laboratorio activo antes de ejecutar las pruebas. En PowerShell: `$env:URBAN_GROCERS_URL = 'https://servidor-del-laboratorio'`. Instalar con `python -m pip install -r requirements.txt` y ejecutar `python -m pytest -v`. Se eliminaron impresiones de respuestas de autenticación y se añadieron tiempos de espera. Cambios revisados estáticamente; no se han reejecutado las pruebas.

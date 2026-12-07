# Prueba QA Automation Junior

Automatización de pruebas para una aplicación móvil Android y una API REST. El proyecto contiene pruebas de API con `pytest` y `requests`, pruebas móviles con Appium, casos documentados y un flujo de integración continua para API.

## Estructura

- `api-tests/specs/test_posts_api.py`: cinco pruebas de API.
- `mobile-tests/test_mobile_app.py`: cuatro pruebas móviles.
- `mobile-tests/pages/`: Page Objects para login, catálogo, producto y carrito.
- `mobile-tests/test_data.py`: datos de prueba de la aplicación móvil.
- `mobile-tests/app/mda-2.3.0-27.apk`: APK de Sauce Labs MyDemoApp usado en las pruebas.
- `TEST_CASES.md`: casos de prueba manuales y automatizados.
- `AI_USAGE.md`: registro del uso de herramientas de IA.
- `.env.example`: ejemplo de configuración de la URL base de API.
- `.github/workflows/api-tests.yml`: ejecución continua de las pruebas de API.
- `reports/`: carpeta local para reportes generados; está excluida de Git.

## Requisitos

Versiones usadas en el entorno de trabajo:

- Windows 11
- Python 3.13.3
- Node.js 24.14.1 y npm 11.11.0
- Appium 3.9.1
- Driver UiAutomator2 8.7.3
- Java 21.0.5
- Android SDK y emulador Android API 36
- Git

Para ejecutar pruebas móviles, el emulador debe estar encendido y aparecer como `emulator-5554`. Appium debe estar ejecutándose en `http://127.0.0.1:4723`.

## Preparar el entorno de Python

Abre PowerShell en la carpeta raíz del repositorio y ejecuta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
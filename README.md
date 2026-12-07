# Prueba QA Automation Junior

Proyecto de automatización de pruebas para una aplicación móvil Android y una API REST. Incluye casos positivos y negativos, validaciones de respuesta, generación de reporte HTML y ejecución de pruebas de API en GitHub Actions.

## Contenido

- `api-tests/specs/test_posts_api.py`: pruebas de API sobre JSONPlaceholder.
- `mobile-tests/test_mobile_app.py`: pruebas de inicio de sesión, navegación al detalle de un producto y carrito.
- `mobile-tests/app/mda-2.3.0-27.apk`: aplicación Android usada en las pruebas.
- `TEST_CASES.md`: diseño de casos de prueba.
- `.github/workflows/api-tests.yml`: flujo de GitHub Actions para las pruebas de API.
- `reports/`: reportes HTML generados localmente.

## Requisitos

Versiones usadas durante la ejecución del proyecto:

- Windows 11.
- Python 3.13.3.
- Node.js 24.14.1 y npm 11.11.0.
- Appium 3.9.1 con el driver UiAutomator2 8.7.3.
- Java 21.0.5, incluido con Android Studio.
- Android SDK y un emulador Android API 36.
- Git.

La automatización móvil necesita que el emulador esté encendido y aparezca como `emulator-5554`.

## Preparación

Abre PowerShell en la carpeta del proyecto:

```powershell
cd "C:\Users\USUARIO\Documents\Codex\2026-11-26\c\outputs\prueba_qa_automatizacion_junior"
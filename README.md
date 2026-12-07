# Prueba QA Automation Junior

Automatización de pruebas para una aplicación móvil Android, una API REST y un flujo de mensajería con Apache Kafka. Incluye casos positivos y negativos, Page Objects móviles, reporte HTML y ejecución continua de las pruebas de API.

## Estructura

- `api-tests/specs/test_posts_api.py`: cinco pruebas de API.
- `event-tests/test_kafka.py`: prueba de publicación y consumo de eventos Kafka.
- `mobile-tests/test_mobile_app.py`: cuatro pruebas móviles.
- `mobile-tests/pages/`: Page Objects para login, catálogo, producto y carrito.
- `mobile-tests/test_data.py`: datos de prueba de la aplicación móvil.
- `mobile-tests/app/mda-2.3.0-27.apk`: APK de Sauce Labs MyDemoApp usado en las pruebas.
- `TEST_CASES.md`: diez casos de prueba automatizados.
- `AI_USAGE.md`: registro del uso de herramientas de IA.
- `.env.example`: variables de entorno de ejemplo.
- `.github/workflows/api-tests.yml`: integración continua de las pruebas de API.
- `reports/`: reportes generados localmente; está excluida de Git.

## Requisitos

Versiones usadas en el entorno de trabajo:

- Windows 11
- Python 3.13.3
- Node.js 24.14.1 y npm 11.11.0
- Appium 3.9.1 y driver UiAutomator2 8.7.3
- Java 21.0.5
- Android SDK y emulador Android API 36
- Docker Desktop
- Git

Para las pruebas móviles, el emulador debe estar encendido y aparecer como `emulator-5554`; Appium debe estar activo en `http://127.0.0.1:4723`.

Las pruebas Kafka necesitan Docker Desktop activo y el contenedor `qa-kafka` en ejecución en el puerto `9092`.

## Preparar Python

Abre PowerShell en la carpeta raíz del repositorio y ejecuta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
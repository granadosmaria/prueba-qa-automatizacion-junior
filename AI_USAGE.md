# Uso de herramientas de inteligencia artificial

## Herramientas utilizadas

- ChatGPT/Codex como apoyo durante el diseño y la implementación de la prueba.
- La persona candidata revisó las sugerencias, las aplicó manualmente y ejecutó las pruebas en su entorno.

## Solicitudes realizadas

Los siguientes prompts son paráfrasis fieles de las solicitudes realizadas durante el trabajo:

1. Ayuda para diseñar pruebas de API con `requests` y `pytest` para un servicio REST público, incluyendo consulta exitosa, creación con datos dinámicos, respuesta negativa, validación de esquema JSON y tiempo de respuesta.

2. Ayuda paso a paso para automatizar con Appium la aplicación MyDemoApp en Android: inicio de sesión válido, usuario bloqueado, apertura del detalle de un producto y validación del carrito. Se pidió avanzar por partes y usar esperas explícitas.

## Ejemplo de error y corrección

- **Sugerencia inicial:** se indicó ejecutar `adb` mediante la ruta construida con la variable `ANDROID_HOME`.
- **Problema observado:** en una sesión de PowerShell esa variable no estaba disponible y el comando falló porque no encontró `adb.exe`.
- **Corrección:** se comprobó la ubicación del SDK y se ejecutó `adb.exe` usando la ruta directa bajo `%LOCALAPPDATA%\Android\Sdk\platform-tools`.
- **Verificación:** el emulador apareció como `emulator-5554` y se identificó el paquete `com.saucelabs.mydemoapp.android`.

## Revisión humana

Las sugerencias de código y comandos se revisaron antes de usarse. La suite local se ejecutó y reportó 9 pruebas aprobadas: 5 de API y 4 móviles. GitHub Actions ejecutó las pruebas de API.
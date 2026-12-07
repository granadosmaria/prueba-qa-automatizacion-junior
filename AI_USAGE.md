# Uso de herramientas de inteligencia artificial

## Herramientas utilizadas

- ChatGPT/Codex como apoyo para diseñar pruebas, explicar comandos y revisar errores.
- La persona candidata revisó las sugerencias, las aplicó manualmente y ejecutó las pruebas en su entorno.

## Solicitudes realizadas

Los siguientes prompts son paráfrasis de las solicitudes realizadas durante el trabajo:

1. Ayuda para diseñar pruebas de API con `requests` y `pytest` para un servicio REST público, incluyendo consulta exitosa, creación con datos dinámicos, respuesta negativa, esquema JSON y tiempo de respuesta.

2. Ayuda paso a paso para automatizar con Appium la aplicación MyDemoApp en Android: inicio de sesión válido, usuario bloqueado, detalle de producto y carrito. Se pidió avanzar por partes y usar esperas explícitas.

3. Ayuda para añadir una prueba Kafka que publique y consuma un evento JSON usando Docker y Python.

## Errores y correcciones

### Variables de entorno al iniciar Appium

- **Problema observado:** Appium informó que no encontraba `ANDROID_HOME` ni `ANDROID_SDK_ROOT`.
- **Causa:** la terminal en la que se inició Appium no tenía disponibles esas variables.
- **Corrección:** se definieron `ANDROID_HOME`, `ANDROID_SDK_ROOT`, `JAVA_HOME` y las rutas del SDK en esa terminal antes de iniciar Appium.
- **Verificación:** las cuatro pruebas móviles pasaron.

### Consumo de mensajes Kafka

- **Problema observado:** la prueba recibió un evento anterior del tópico y comparó su identificador con el del evento recién publicado.
- **Causa:** el tópico conserva mensajes y el consumidor estaba configurado para comenzar desde el más antiguo.
- **Corrección:** el consumidor ahora continúa leyendo hasta encontrar el evento con el identificador único de la ejecución.
- **Verificación:** la prueba Kafka pasó por separado y luego pasó en la suite completa.

## Revisión humana

Las sugerencias de código y comandos se revisaron antes de usarse. La suite completa terminó con **10 pruebas aprobadas**: 5 de API, 4 móviles y 1 de Kafka. GitHub Actions ejecuta las pruebas de API.
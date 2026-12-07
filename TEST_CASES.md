# Casos de prueba

**Proyecto:** Automatización QA Junior  
**Aplicación móvil:** Sauce Labs My Demo App para Android  
**API:** JSONPlaceholder  
**Total:** 9 casos; los 9 están automatizados.

| ID | Título | Precondiciones | Pasos | Resultado esperado | Prioridad | ¿Automatizado? |
|---|---|---|---|---|---|---|
| TC-01 | Inicio de sesión válido | Emulador Android disponible; Appium Server activo; APK disponible; usuario de prueba válido. | 1. Abrir la aplicación. <br> 2. Abrir el menú y entrar a Log In. <br> 3. Ingresar `bod@example.com` y `10203040`. <br> 4. Tocar Login. | Se abre el catálogo de productos y se muestra Products. | Alta | Sí |
| TC-02 | Inicio de sesión con usuario bloqueado | Emulador Android disponible; Appium Server activo; APK disponible. | 1. Abrir la aplicación. <br> 2. Entrar a Log In. <br> 3. Ingresar `alice@example.com` y `10203040`. <br> 4. Tocar Login. | Se muestra el mensaje `Sorry this user has been locked out.` y no se inicia sesión. | Alta | Sí |
| TC-03 | Abrir detalle de Sauce Labs Backpack | Emulador Android disponible; Appium Server activo; aplicación abierta en el catálogo. | 1. Ubicar Sauce Labs Backpack. <br> 2. Seleccionar la imagen del producto. | Se abre el detalle de Sauce Labs Backpack y aparece la acción Add to cart. | Alta | Sí |
| TC-04 | Agregar mochila al carrito | Emulador Android disponible; Appium Server activo; aplicación abierta en el catálogo. | 1. Abrir el detalle de Sauce Labs Backpack. <br> 2. Tocar Add to cart. <br> 3. Abrir el carrito. | El contador muestra 1 artículo; el carrito contiene Sauce Labs Backpack y el total es `$ 29.99`. | Alta | Sí |
| TC-05 | Consultar publicación existente | Conexión a Internet; API JSONPlaceholder disponible. | 1. Enviar GET a `/posts/1`. <br> 2. Revisar estado y cabecera Content-Type. | La respuesta tiene estado 200 y Content-Type comienza con `application/json`. | Alta | Sí |
| TC-06 | Crear publicación con datos dinámicos | Conexión a Internet; API JSONPlaceholder disponible. | 1. Crear un título único con marca de tiempo. <br> 2. Enviar POST a `/posts` con title, body y userId. <br> 3. Revisar estado y respuesta. | La respuesta tiene estado 201, devuelve los datos enviados y contiene un id. | Alta | Sí |
| TC-07 | Consultar publicación inexistente | Conexión a Internet; API JSONPlaceholder disponible. | 1. Enviar GET a `/posts/999999`. <br> 2. Revisar estado, Content-Type y cuerpo. | La respuesta tiene estado 404, Content-Type JSON y cuerpo vacío representado como `{}`. | Media | Sí |
| TC-08 | Validar contrato JSON de una publicación | Conexión a Internet; API JSONPlaceholder disponible. | 1. Enviar GET a `/posts/1`. <br> 2. Validar la respuesta contra el esquema JSON definido. | La respuesta incluye userId e id como enteros y title y body como cadenas; no contiene campos adicionales. | Alta | Sí |
| TC-09 | Validar tiempo de respuesta de GET | Conexión a Internet; API JSONPlaceholder disponible. | 1. Enviar GET a `/posts/1`. <br> 2. Medir el tiempo de respuesta reportado por Requests. | El estado es 200 y la respuesta llega en menos de 1,5 segundos. | Media | Sí |

## Criterio de priorización

Los flujos de inicio de sesión, navegación al producto y agregar al carrito tienen prioridad alta porque un fallo impediría al usuario entrar, encontrar un producto o completar una acción central de la tienda.  
La consulta GET, creación POST y validación del contrato también tienen prioridad alta porque comprueban que la API responde con datos utilizables y con la estructura esperada.  
El caso del usuario bloqueado protege el control de acceso y verifica que la aplicación rechace una cuenta no habilitada.  
El recurso inexistente y el umbral de latencia tienen prioridad media: validan manejo de errores y rendimiento, pero no bloquean por sí solos los flujos principales.
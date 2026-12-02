#  Proyecto Urban Routes Automation
## Descripción del proyecto
Urban Routes es una aplicación web diseñada para planificar rutas y solicitar servicios de transporte de manera eficiente. La plataforma permite a los usuarios calcular el tiempo y costo de sus viajes, así como personalizar su experiencia seleccionando distintos tipos de transporte y servicios adicionales.

El sistema integra funcionalidades de planificación de rutas con la solicitud de taxis, ofreciendo opciones avanzadas como la selección de tarifas, comunicación con el conductor y la inclusión de artículos adicionales durante el viaje.


## Contenido del Proyecto

Este proyecto contiene la automatización de pruebas end-to-end (E2E) para la aplicación **Urban Routes**, enfocada en validar el flujo completo de solicitud de un servicio de taxi y sus funcionalidades asociadas.

El objetivo principal es garantizar que la aplicación funcione correctamente desde la perspectiva del usuario, validando tanto la interacción con la interfaz como la correcta ejecución de la lógica de negocio en cada etapa del proceso.

## Alcance de las pruebas

Las pruebas cubren el flujo completo de reserva de un taxi, incluyendo:

### Configuración de la ruta
- Ingreso de dirección de origen y destino  
- Validación de campos y visualización en el mapa  
- Verificación de comportamiento ante datos válidos e inválidos  


### Selección del servicio
- Elección de tarifa (ej. **Business**)  
- Validación de actualización dinámica de opciones disponibles  


### Autenticación del usuario
- Ingreso de número telefónico  
- Captura automática del código SMS mediante logs del navegador  
- Validación del flujo de verificación  


### Gestión de pago
- Adición de tarjeta de crédito  
- Validación de formularios y almacenamiento de datos  


### Interacción con el conductor
- Envío de mensajes personalizados  
- Verificación de persistencia de la información  


### Servicios adicionales
#### Selección de artículos extra:
  - Mantas  
  - Pañuelos  
  - Helados (incluyendo validación de cantidad)  


### Confirmación del servicio
- Aparición del modal de búsqueda de taxi  
- Verificación de la asignación del conductor  
- Validación de la información mostrada al usuario  



## Objetivo
Garantizar que la experiencia de usuario en **Urban Routes** sea fluida, confiable y libre de errores, validando cada punto crítico del proceso de solicitud de transporte mediante pruebas automatizadas escalables.

## Tecnologías y tecnicas utilizadas
El proyecto está construido utilizando herramientas modernas para el desarrollo y validación de APIs, priorizando simplicidad, escalabilidad y buenas prácticas de testing.

### Lenguaje
- **Lenguaje:** Python 3.x  
- **Framework de testing:** Pytest  
- **Automatización:** Selenium WebDriver  
- **Patrón de diseño:** Page Object Model (POM)  
- **Gestión de datos:** Diccionarios centralizados  
- **Logs y debugging:** Performance Logs del navegador  

Estas herramientas permiten construir una suite de pruebas robusta, mantenible y escalable, capaz de simular el comportamiento real del usuario.


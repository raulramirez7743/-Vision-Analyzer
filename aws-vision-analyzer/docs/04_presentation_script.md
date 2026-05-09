# Guion de Presentación (5 Minutos)

Este guion está diseñado para que lo leas o memorices. Está estructurado para captar la atención del profesor, explicar exactamente qué servicios de AWS usaste y demostrar dominio técnico sin ser excesivamente teórico.

---

## Minuto 0:00 - 1:00: Introducción y El "No a la Consola"
**Tú:** "Buenos días profesor y compañeros. Hoy les presento mi proyecto final: **AWS Vision Analyzer**, una aplicación web inteligente que analiza imágenes en milisegundos. 

Antes de mostrarles la aplicación, quiero destacar que cumplí con la regla número 1 del proyecto: **Cero clics en la consola de AWS**. Toda la infraestructura que van a ver fue creada automáticamente mediante un script de **Infraestructura como Código (IaC)** escrito en Python usando la librería `Boto3`. Con un solo comando, el script empaqueta el código, crea la función Lambda, despliega el API Gateway y configura los permisos."

## Minuto 1:00 - 2:30: Arquitectura (¿Qué servicios usamos?)
**Tú:** "La aplicación utiliza una arquitectura 100% **Serverless**. Funciona con 3 servicios principales conectados entre sí:

1. Primero, tenemos el **Amazon API Gateway**, que funciona como nuestra puerta de entrada segura. Recibe la imagen directamente desde la página web a través de una petición HTTP.
2. El API Gateway dispara **AWS Lambda**, que es nuestro cerebro de procesamiento. Aquí es donde corre mi código Python, sin necesidad de administrar ningún servidor (EC2), lo que reduce los costos a cero cuando no se usa.
3. Finalmente, Lambda se comunica con **Amazon Rekognition**, el motor de Inteligencia Artificial visual de AWS. Rekognition analiza los píxeles y nos devuelve un JSON con las etiquetas de los objetos detectados y sus coordenadas."

## Minuto 2:30 - 3:30: Demostración en Vivo y el "Visor de Rayos X"
*(Abre tu Frontend en Live Server)*
**Tú:** "Vamos a la demostración en vivo. Voy a subir una fotografía... *(Sube la foto y dale a analizar)*.
En tiempo real, la imagen viajó a AWS y regresó con estos resultados.

Quiero que noten esta función especial en el Frontend: el **Visor de Rayos X**. Modifiqué la función Lambda para que Rekognition no solo me devuelva el nombre del objeto, sino también sus **Bounding Boxes** (coordenadas espaciales). Con JavaScript, dibujo estas cajas sobre la foto. Como pueden ver, si paso el mouse sobre la etiqueta de 'Carro', la caja correspondiente brilla en la foto, y viceversa."

## Minuto 3:30 - 4:30: Resiliencia y Funciones Empresariales
**Tú:** "Parte del requerimiento era demostrar **Resiliencia**. ¿Qué pasa si el usuario sube un archivo corrupto en lugar de una foto? Mi código en Lambda atrapa el error `InvalidImageFormatException` de Rekognition y en lugar de 'romper' el sistema, devuelve un error 500 controlado que el Frontend muestra amigablemente.

Además, agregué funciones de grado empresarial, como guardar el historial de forma local, un switch para Modo Oscuro y un botón para exportar los datos crudos en `.json`."

## Minuto 4:30 - 5:00: Conclusión
**Tú:** "En conclusión, este proyecto demuestra que uniendo los bloques correctos de AWS (API Gateway, Lambda y Rekognition) podemos crear una aplicación de Inteligencia Artificial compleja, segura, con una interfaz profesional y, gracias al modelo Serverless, increíblemente económica. Gracias, quedo atento a sus preguntas."

---

## Posibles Preguntas del Profesor y Respuestas

**Profesor:** *¿Por qué usar AWS Lambda en lugar de una instancia EC2?*
**Respuesta:** "Porque EC2 requiere que el servidor esté encendido 24/7, cobrando por hora y requiriendo mantenimiento del sistema operativo. Lambda es basado en eventos, escala a miles de peticiones automáticamente y solo se cobra por los milisegundos de uso. Es mucho más barato y eficiente."

**Profesor:** *¿Cómo resolviste el problema de las credenciales de AWS Academy?*
**Respuesta:** "Dado que AWS Academy no permite crear roles nuevos, en mi script de automatización (`deploy.py`) configuré a Lambda para que utilice el `LabRole` por defecto. Esto le da los permisos necesarios para ejecutar Rekognition sin romper las reglas del Learner Lab."

**Profesor:** *¿Cómo lograste dibujar los cuadritos sobre la foto?*
**Respuesta:** "Configuré la llamada a la API de Rekognition para que me devuelva la propiedad `Instances`. Esto contiene las coordenadas top, left, width y height en porcentajes. En el Frontend, utilicé CSS dinámico para dibujar cuadros absolutos (`divs`) que coinciden exactamente con esos porcentajes sobre la imagen."

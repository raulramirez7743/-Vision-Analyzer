# Informe Final y Guía Técnica: AWS Vision Analyzer

**Materia:** Computación en la Nube  
**Proyecto:** Sistema Inteligente de Análisis de Imágenes con IA Serverless  

---

## 1. Resumen del Proyecto
**AWS Vision Analyzer** es una aplicación web moderna que utiliza Inteligencia Artificial para identificar objetos, paisajes y escenas dentro de cualquier fotografía. La magia detrás de esta aplicación radica en su arquitectura **Serverless (Sin Servidor)** alojada 100% en Amazon Web Services (AWS), lo que significa que no hay servidores físicos que mantener, el sistema escala automáticamente y solo se cobra por los milisegundos de uso exacto.

Además, cuenta con una interfaz profesional (Frontend) que incluye un "Visor de Rayos X", historial de análisis y modo oscuro.

---

## 2. ¿Qué servicios de AWS usamos y para qué sirven?

Para que el proyecto funcione, conectamos tres servicios principales de AWS como si fueran piezas de Lego:

### 🚪 1. Amazon API Gateway (La Puerta de Entrada)
*   **¿Qué hace?:** Es el "puente" que conecta el navegador de internet (la página web) con la nube de AWS.
*   **¿Para qué lo usamos?:** Cuando le das clic al botón "Analizar con IA", el navegador manda la imagen a una URL (un Endpoint). El API Gateway recibe esa imagen de forma segura (usando reglas de CORS) y se la entrega inmediatamente a nuestra función Lambda.

### 🧠 2. AWS Lambda (El Cerebro)
*   **¿Qué hace?:** Es un servicio de cómputo donde subes tu código (en nuestro caso, Python) y AWS lo ejecuta solo cuando se necesita. No tienes que encender ni apagar ninguna computadora.
*   **¿Para qué lo usamos?:** Lambda recibe la imagen del API Gateway, la decodifica (porque viene en un formato llamado Base64), y se la manda al servicio de IA. Luego, recibe los resultados, los limpia y se los manda de regreso a la página web en un formato estructurado (JSON).

### 👁️ 3. Amazon Rekognition (Los Ojos / La IA)
*   **¿Qué hace?:** Es el servicio de Machine Learning e Inteligencia Artificial visual de AWS.
*   **¿Para qué lo usamos?:** Lambda le pasa la foto a Rekognition. Esta IA súper entrenada escanea los píxeles y nos devuelve una lista de todo lo que encontró (Ej: "Carro", "Perro", "Naturaleza"). Además, nos devuelve el **Porcentaje de Confianza** (qué tan seguro está de lo que vio) y las **Coordenadas exactas (Bounding Boxes)** de dónde está ese objeto en la foto.

---

## 3. ¿Cómo funciona la Lógica del "Visor de Rayos X"? (La Magia del Frontend)

Una de las características más avanzadas del proyecto es el dibujo de **Cajas Delimitadoras (Bounding Boxes)** sobre la fotografía. Esto se logra sin sobrecargar AWS, repartiendo el trabajo:

1.  **En el Backend (AWS Lambda):** Le pedimos a Rekognition que, además de los nombres de los objetos, nos devuelva un campo llamado `Instances`. Este campo contiene coordenadas (Izquierda, Arriba, Ancho y Alto) en formato de porcentaje.
2.  **En el Frontend (JavaScript):** Nuestro código en el navegador toma esos porcentajes y dibuja `divs` (cuadros transparentes con bordes de color) posicionados de manera "absoluta" sobre la imagen original. 
3.  **Interactividad:** Programamos eventos "Hover" (pasar el mouse). Si el usuario pasa el mouse por un cuadro en la foto, el código busca la tarjeta de resultados con el mismo nombre y la ilumina. ¡Todo ocurre en el navegador del usuario en milisegundos!

---

## 4. Funciones Adicionales del Proyecto
Además de la IA, la aplicación cuenta con características de nivel empresarial:
*   **Modo Oscuro/Claro:** Mejora la experiencia de usuario y guarda la preferencia en el `localStorage` del navegador.
*   **Historial de Análisis:** Guarda las últimas 5 imágenes analizadas en la memoria caché del navegador para no perder el trabajo.
*   **Exportación de Datos:** Permite descargar los resultados puros de la IA en formato `.json`, ideal para análisis de datos o integraciones con otros sistemas.

---

## 5. Guía de Despliegue (Regla: No Clics en Consola)
Para cumplir con el requisito de automatización, el proyecto utiliza **Infraestructura como Código (IaC)** mediante el SDK de AWS para Python (**Boto3**).

**Pasos para el despliegue:**
1.  Se ejecuta `python deploy/deploy.py`.
2.  El script realiza automáticamente todo el trabajo pesado: empaqueta el código Python en un ZIP, crea la función Lambda, despliega el API Gateway, le da los permisos necesarios y **actualiza automáticamente el archivo `app.js` del frontend** con la nueva URL de conexión.

---

## 6. Pruebas de Resiliencia (¿Qué pasa si algo falla?)
*   **Imágenes muy pesadas:** Si el usuario sube una imagen de más de 5MB, el Frontend bloquea la petición antes de enviarla, ahorrando costos y ancho de banda en AWS.
*   **Archivos corruptos o formatos inválidos:** Si se burla el frontend y llega un archivo corrupto a Lambda, Amazon Rekognition lanzará un error `InvalidImageFormatException`. Lambda lo atrapa (Try/Catch) y devuelve un error 500 controlado para que la página web muestre una alerta amigable en lugar de "romperse" o congelarse.

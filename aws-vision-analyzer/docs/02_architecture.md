# Arquitectura del Sistema

El proyecto "AWS Vision Analyzer" está diseñado bajo el paradigma **Serverless** (sin servidor) y **Event-Driven** (basado en eventos). Esto significa que los componentes solo se ejecutan en respuesta a una acción específica, optimizando drásticamente los costos y recursos.

## 1. Diagrama de Arquitectura

```text
[ Usuario ] 
    │
    │ 1. Selecciona y sube imagen (a través de frontend web)
    ▼
[ Amazon S3 ] (Bucket de entrada)
    │
    │ 2. Evento S3 Trigger (ObjectCreated)
    ▼
[ AWS Lambda ] (Backend Serverless - Python)
    │
    │ 3. Llama a la API detect_labels()
    ▼
[ Amazon Rekognition ] (Servicio de IA)
    │
    │ 4. Devuelve lista de etiquetas (Labels) y confianza (%)
    ▼
[ AWS Lambda ]
    │
    │ 5. Procesa el JSON y lo envía como respuesta
    ▼
[ Frontend Web ] (Muestra las tarjetas con resultados al usuario)
```

## 2. Explicación de los Servicios AWS

*   **Amazon S3 (Simple Storage Service):** Actúa como el almacenamiento principal del proyecto. Guarda las imágenes subidas por el usuario. Es el punto de entrada de los datos. En nuestra arquitectura, también podríamos usar S3 para alojar los archivos estáticos de la web (HTML/CSS/JS).
*   **AWS Lambda:** Es el núcleo de cómputo del sistema. Es una función en Python que "duerme" hasta que S3 le avisa que hay una foto nueva. Cuando despierta, coordina la comunicación entre S3 y Rekognition.
*   **Amazon Rekognition:** Es el servicio de Machine Learning gestionado. No necesitamos saber de IA para usarlo; simplemente le pasamos la imagen y nos devuelve el análisis estructurado.
*   **AWS IAM (Identity and Access Management):** Aunque invisible en el diagrama, es crucial. Le da permiso a Lambda para leer de S3 y para hablar con Rekognition. Sin los roles de IAM adecuados, los servicios no pueden comunicarse por seguridad.

## 3. Ventajas de esta Arquitectura Serverless

1.  **Escalabilidad Automática:** Si nuestra app se vuelve viral y recibe 1,000 imágenes por segundo, AWS Lambda creará 1,000 instancias concurrentes para manejarlas sin que el sistema se caiga.
2.  **Alta Disponibilidad:** Los servicios como S3 y Lambda se replican automáticamente en múltiples Zonas de Disponibilidad (Data Centers separados por kilómetros).
3.  **Bajo Acoplamiento:** Los componentes son independientes. Si queremos cambiar Rekognition por otro servicio en el futuro, solo modificamos unas líneas en Lambda sin afectar a S3 ni al Frontend.

## 4. Seguridad Básica Implementada

*   **Principio de Menor Privilegio (PoLP):** La función Lambda solo tiene permisos para leer del bucket S3 específico de este proyecto y ejecutar `rekognition:DetectLabels`. No tiene permisos para borrar datos ni administrar usuarios.
*   **CORS (Cross-Origin Resource Sharing):** Configuramos políticas para que solo nuestro frontend web pueda realizar llamadas a la API o al bucket, evitando que otros dominios roben nuestros recursos.

## 5. Optimización de Costos en AWS Academy

Este proyecto es ideal para el **Learner Lab** porque su costo es prácticamente nulo:
*   **S3:** Los primeros 5GB son parte de la capa gratuita. Las imágenes pesan unos pocos MBs.
*   **Lambda:** El primer millón de solicitudes al mes es gratis.
*   **Rekognition:** Permite analizar hasta 1,000 imágenes al mes gratis durante el primer año.

**Gasto estimado mensual para pruebas universitarias:** $0.00 USD.

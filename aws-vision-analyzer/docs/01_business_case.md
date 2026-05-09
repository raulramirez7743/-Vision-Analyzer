# Caso de Negocio: Sistema Inteligente de Análisis de Imágenes con AWS

**Nombre Clave del Proyecto:** AWS Vision Analyzer

## 1. Descripción General
El **Sistema Inteligente de Análisis de Imágenes con AWS** es una aplicación web serverless diseñada para procesar imágenes cargadas por los usuarios y extraer automáticamente información valiosa sobre su contenido. Utilizando inteligencia artificial, el sistema puede identificar objetos, escenas y conceptos dentro de la imagen, mostrando los resultados en tiempo real a través de una interfaz de usuario moderna.

## 2. Problema que Resuelve
En la actualidad, las empresas generan miles de imágenes diarias (inventarios, redes sociales, inspecciones de calidad). Clasificar y extraer información de estas imágenes manualmente requiere una cantidad masiva de horas-hombre, es propenso a errores y no es escalable. 
Este proyecto automatiza la clasificación de imágenes, reduciendo el tiempo de procesamiento de minutos a milisegundos.

## 3. Justificación
Adoptar un enfoque basado en la nube y Serverless (sin servidor) permite construir este sistema sin la necesidad de administrar servidores físicos o máquinas virtuales. El uso de AWS Academy Learner Lab nos proporciona las herramientas exactas que se utilizan en la industria, permitiendo construir una solución de grado empresarial a muy bajo costo (pagando solo por lo que se usa).

## 4. Objetivos

### Objetivo General
Desarrollar e implementar una arquitectura web Serverless en AWS que permita la carga, almacenamiento y análisis automático de imágenes utilizando servicios de Inteligencia Artificial gestionados.

### Objetivos Específicos
1. Implementar almacenamiento seguro y escalable utilizando **Amazon S3**.
2. Automatizar procesos de backend mediante funciones **AWS Lambda**.
3. Integrar capacidades de visión artificial mediante **Amazon Rekognition**.
4. Construir una interfaz de usuario atractiva y responsiva con **HTML, CSS y JavaScript**.
5. Demostrar el uso de buenas prácticas de IAM (Identity and Access Management) otorgando el mínimo privilegio necesario.

## 5. Beneficios de la Solución
- **Reducción de Costos:** Al ser *Serverless*, si no se analiza ninguna imagen, el costo es literalmente $0.
- **Escalabilidad Infinita:** S3 y Lambda escalan automáticamente. Si 100 usuarios suben imágenes al mismo tiempo, AWS enciende 100 lambdas en paralelo.
- **Mantenimiento Cero:** No hay sistema operativo que actualizar ni parches de seguridad que aplicar en los servidores.
- **Alta Precisión:** Amazon Rekognition utiliza modelos de IA entrenados con miles de millones de imágenes por Amazon.

## 6. Tecnologías Utilizadas
- **Frontend:** HTML5, CSS3 (Variables, Flexbox, Glassmorphism), Vanilla JavaScript.
- **Almacenamiento:** Amazon S3 (Simple Storage Service).
- **Cómputo Backend:** AWS Lambda (Python 3.12).
- **Inteligencia Artificial:** Amazon Rekognition.
- **Desarrollo Local:** Visual Studio Code, Windows PowerShell.

---

## Explicación Sencilla para Exposición Universitaria

> *"Imaginemos que somos una empresa de comercio electrónico y los usuarios suben fotos de productos todos los días. En lugar de tener a una persona mirando cada foto y escribiendo qué hay en ella, creamos este sistema. El usuario sube la foto a nuestra página. La página se la entrega a Amazon S3, que es como un disco duro infinito en la nube. S3, al recibir la foto, le avisa inmediatamente a AWS Lambda, que es como un pequeño robot programador. Lambda toma la foto y se la muestra a Amazon Rekognition, que es el 'cerebro inteligente' del sistema. Rekognition mira la foto y dice: 'Veo un Perro con 98% de seguridad y un Parque con 95%'. Lambda toma esas respuestas y nos las devuelve a nuestra página web al instante. Todo esto sin que nosotros hayamos tenido que configurar ni encender una sola computadora física."*

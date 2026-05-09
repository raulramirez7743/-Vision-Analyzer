# AWS Vision Analyzer 🚀

![Arquitectura Serverless](https://img.shields.io/badge/Architecture-Serverless-orange)
![AWS](https://img.shields.io/badge/AWS-Academy-232F3E?logo=amazon-aws)
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Completed-success)

Sistema Inteligente de Análisis de Imágenes en la nube utilizando arquitectura Serverless. Este proyecto permite a los usuarios subir imágenes a través de una interfaz web moderna, procesarlas mediante IA y obtener etiquetas descriptivas del contenido al instante.

## 🌟 Características Principales
*   **100% Serverless:** Escala a cero y tiene costos operativos mínimos.
*   **Inteligencia Artificial Integrada:** Utiliza Amazon Rekognition para el análisis avanzado de imágenes.
*   **Interfaz de Usuario Moderna:** Frontend atractivo con Glassmorphism diseñado para una excelente experiencia de usuario.
*   **Código Limpio:** Estructurado siguiendo las mejores prácticas de la industria y la regla del "Menor Privilegio" en IAM.

## 🏗️ Arquitectura del Sistema
El sistema se compone de los siguientes servicios nativos de AWS:
1.  **Frontend Web (HTML/JS/CSS):** Interfaz estática.
2.  **AWS Lambda (Python):** Lógica de negocio ("cerebro" conectivo).
3.  **Amazon Rekognition:** Servicio de Machine Learning.
4.  **IAM (Identity and Access Management):** Gestión de permisos.

## 📂 Estructura del Proyecto

```text
aws-vision-analyzer/
│
├── docs/                      # 📖 Documentación técnica detallada
│   ├── 01_business_case.md    # Caso de uso y objetivos del proyecto
│   ├── 02_architecture.md     # Explicación de la arquitectura y flujos
│   ├── 03_step_by_step.md     # Guía de despliegue en AWS Academy
│   ├── 04_presentation.md     # Guion de presentación para exposición
│   └── 05_future_scope.md     # Propuestas de escalabilidad a nivel empresarial
│
├── frontend/                  # 🎨 Interfaz de Usuario
│   ├── index.html             # Estructura principal
│   ├── styles.css             # Diseño moderno y UI
│   └── app.js                 # Lógica de conexión con AWS Lambda
│
├── lambda/                    # ⚙️ Código Backend Serverless
│   ├── analyze_image.py       # Función principal en Python (boto3)
│   └── requirements.txt       # Dependencias
│
└── README.md                  # Este archivo
```

## 🚀 Despliegue Automático (Sin clics en la consola AWS)

> Este proyecto cumple con el requisito de **no usar la consola web** para crear infraestructura. Todo se despliega con un script de Python.

### Pre-requisitos
```powershell
pip install boto3
```

### Paso 1 — Configura tus credenciales de AWS Academy
1. En tu Learner Lab, haz clic en **"AWS Details"**
2. Copia las 3 credenciales (Access Key, Secret Key, Session Token)
3. Pégalas en el archivo `deploy/setup_credentials.py`
4. Ejecuta:
```powershell
python deploy/setup_credentials.py
```

### Paso 2 — Despliega toda la infraestructura
```powershell
python deploy/deploy.py
```
Este script crea Lambda, la Function URL y actualiza el frontend automáticamente.

### Paso 3 — Abre el Frontend
Instala la extensión **Live Server** en VS Code → Clic derecho en `frontend/index.html` → *Open with Live Server*

### Destruir la infraestructura (limpiar recursos)
```powershell
python deploy/destroy.py
```

## 👨‍💻 Autor
Desarrollado como proyecto final de computación en la nube. Demuestra dominio en infraestructura Serverless, Machine Learning gestionado y desarrollo Frontend/Backend.

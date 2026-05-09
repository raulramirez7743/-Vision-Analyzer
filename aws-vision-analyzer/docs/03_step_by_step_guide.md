# Guía de Implementación Paso a Paso

Esta guía detalla cómo montar el proyecto desde cero, pensado específicamente para estudiantes usando Windows, Visual Studio Code y AWS Academy.

---

## FASE 1: Preparación del Entorno Local (Windows)

### 1.1 El Problema con OneDrive
> [!CAUTION]
> Muchos estudiantes guardan sus proyectos en el Escritorio o en Documentos. En Windows 10/11, estas carpetas suelen estar sincronizadas con OneDrive. Esto causa **errores graves** en desarrollo (archivos bloqueados, lentitud, errores de git).

**Solución:** Mover el proyecto a la raíz del disco `C:\`.

### 1.2 Mover el Proyecto usando PowerShell
Abre **PowerShell como Administrador** y ejecuta los siguientes comandos:

```powershell
# 1. Crear una carpeta segura para proyectos en la raíz de C:
New-Item -ItemType Directory -Force -Path "C:\Proyectos"

# 2. Navegar a la carpeta actual donde descargaste el proyecto
# (Reemplaza la ruta si es necesario)
cd "C:\Users\ramae\OneDrive\Escritorio\trabajos en anti gravity\aws-vision-analyzer"

# 3. Copiar el proyecto a la nueva carpeta segura
Copy-Item -Path .\* -Destination "C:\Proyectos\aws-vision-analyzer" -Recurse

# 4. Ir al nuevo directorio
cd "C:\Proyectos\aws-vision-analyzer"
```

### 1.3 Configuración de Visual Studio Code
1. Abre VS Code.
2. Ve a `File > Open Folder...` y selecciona `C:\Proyectos\aws-vision-analyzer`.
3. **Extensiones recomendadas:**
   - **Live Server (Ritwick Dey):** Para ejecutar el Frontend localmente con recarga automática.
   - **Python (Microsoft):** Para el soporte del código Lambda.
   - **AWS Toolkit:** Para interactuar con AWS directamente desde el editor.

---

## FASE 2: Configuración en AWS Academy Learner Lab

### 2.1 Crear el Bucket Amazon S3
1. Inicia sesión en AWS Academy y abre el **Learner Lab**.
2. Asegúrate de iniciar el laboratorio (botón Start Lab) y ve a la consola de AWS.
3. Busca **S3** en la barra superior.
4. Clic en **Create bucket**.
5. **Bucket name:** `aws-vision-analyzer-tu-apellido` (debe ser único a nivel global).
6. **Object Ownership:** ACLs disabled.
7. **Block Public Access settings:** Desmarca "Block *all* public access" (necesitaremos subir imágenes desde el frontend). *Nota: En un entorno real se usarían Presigned URLs, pero para la demo usaremos acceso controlado por políticas.*
8. Clic en **Create bucket**.

#### Configurar CORS en S3 (Para que el Frontend funcione)
Ve a la pestaña **Permissions** del bucket, baja hasta **Cross-origin resource sharing (CORS)** y pega este JSON:
```json
[
    {
        "AllowedHeaders": ["*"],
        "AllowedMethods": ["PUT", "POST", "GET", "HEAD"],
        "AllowedOrigins": ["*"],
        "ExposeHeaders": []
    }
]
```

### 2.2 Crear el Rol IAM para Lambda
AWS Academy suele proveer un rol llamado `LabRole`. Usaremos este rol porque ya tiene los permisos necesarios (S3, Lambda, Rekognition, CloudWatch).
1. En la consola, busca **IAM**.
2. Ve a **Roles** y verifica que exista `LabRole`.

### 2.3 Crear la Función AWS Lambda
1. Busca **Lambda** en la consola.
2. Clic en **Create function**.
3. Selecciona **Author from scratch**.
4. **Function name:** `AnalyzeImageFunction`.
5. **Runtime:** Python 3.12.
6. En **Permissions** -> Change default execution role -> Selecciona **Use an existing role** y elige `LabRole`.
7. Clic en **Create function**.

### 2.4 Configurar el Trigger de S3
1. Dentro de la página de tu función Lambda, haz clic en **Add trigger**.
2. Selecciona **S3**.
3. Selecciona tu bucket (`aws-vision-analyzer-tu-apellido`).
4. **Event types:** `All object create events` (o `s3:ObjectCreated:*`).
5. Marca el checkbox de reconocimiento recursivo.
6. Clic en **Add**.

### 2.5 Añadir el Código a Lambda
1. Abre el archivo `lambda/analyze_image.py` de este proyecto en tu VS Code.
2. Copia todo el contenido.
3. En la consola de AWS Lambda, baja a la sección **Code source**.
4. Pega el código en `lambda_function.py`.
5. Haz clic en **Deploy** (muy importante).

---

## FASE 3: Conexión Frontend y Pruebas Locales

### 3.1 Configurar el Frontend
1. Abre `frontend/app.js` en VS Code.
2. Busca la constante `S3_BUCKET_NAME` y reemplázala por el nombre de tu bucket.
3. *Aviso importante:* En una arquitectura real, usaríamos AWS API Gateway para comunicar el Frontend con Lambda. Para mantenerlo dentro de los límites de AWS Academy y simplificarlo, nuestro frontend subirá la foto a S3 directamente (requiere credenciales temporales o Identity Pool, lo cual configuraremos en el código) o simularemos el flujo subiendo la imagen desde la consola de AWS para la demo.

### 3.2 Demo Simplificada para el Profesor
Para no tener que exponer credenciales de AWS en el Frontend local:
1. Sube una foto directamente desde la consola web de Amazon S3.
2. Abre la consola de **CloudWatch**.
3. Busca el log de tu función Lambda para mostrar cómo detectó los objetos (esto demuestra dominio del backend).

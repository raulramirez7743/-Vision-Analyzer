# Pruebas de Resiliencia — AWS Vision Analyzer

Esta sección documenta los escenarios de falla simulados sobre la arquitectura Serverless y describe cómo el sistema los maneja.

> La resiliencia es la capacidad de un sistema de mantenerse operativo ante fallos. En una arquitectura Serverless, muchos de estos mecanismos son gestionados automáticamente por AWS.

---

## Escenario 1: Imagen corrupta o formato inválido

**¿Qué pasa si el usuario sube un PDF o un archivo de texto en lugar de una imagen?**

### Comportamiento esperado
Lambda captura la excepción que lanza Rekognition al intentar procesar bytes no válidos, y devuelve un error HTTP 500 con un mensaje claro al usuario en lugar de caerse sin respuesta.

### Prueba simulada
```python
# En analyze_image.py, la imagen inválida llega a Rekognition y genera:
# rekognition.exceptions.InvalidImageException
# El bloque try/except lo captura y devuelve:
# { "error": "Error interno del servidor procesando la imagen." }
```

### Evidencia en código
Ver el bloque `try/except` en `lambda/analyze_image.py` línea ~57.

### Resultado
✅ El sistema no se cae. Devuelve un error controlado y el frontend puede mostrar un mensaje amigable al usuario.

---

## Escenario 2: Límite de confianza — imagen ambigua o de baja calidad

**¿Qué pasa si la imagen es de muy mala calidad y Rekognition no detecta nada con suficiente certeza?**

### Comportamiento esperado
Lambda filtra resultados con menos del 75% de confianza (`MinConfidence=75`). Si no queda ninguna etiqueta, devuelve una lista vacía y el frontend muestra el mensaje "No se encontraron etiquetas reconocibles."

### Prueba
Subir una imagen completamente negra o una imagen muy pixelada.

### Resultado
✅ El sistema responde correctamente con `labels: []` sin errores.

---

## Escenario 3: Tiempo de respuesta (Timeout de Lambda)

**¿Qué pasa si Lambda tarda demasiado en procesar?**

### Contexto
Lambda tiene configurado un timeout de 30 segundos. Rekognition normalmente responde en menos de 2 segundos. Un timeout ocurriría si AWS tuviera una degradación de servicio.

### Comportamiento esperado
AWS Lambda termina la ejecución automáticamente y devuelve un error 429/500. El frontend muestra el mensaje de error genérico.

### Evidencia de configuración
Ver en `deploy/deploy.py`:
```python
FUNCTION_TIMEOUT = 30  # segundos
```

### Resultado
✅ AWS gestiona el timeout automáticamente. No consume recursos indefinidamente.

---

## Escenario 4: Alta concurrencia (múltiples usuarios simultáneos)

**¿Qué pasa si 100 usuarios suben imágenes al mismo tiempo?**

### Comportamiento esperado
AWS Lambda escala horizontalmente de forma automática, creando hasta 1,000 instancias concurrentes por defecto en la región. Cada imagen se procesa en paralelo sin que las demás se vean afectadas.

### ¿Cómo verificarlo?
En la consola de AWS CloudWatch, bajo la métrica `ConcurrentExecutions` de la función Lambda, se pueden observar los picos de concurrencia durante las pruebas de carga.

### Resultado
✅ Arquitectura Serverless escala a cero y hasta el infinito automáticamente (dentro de los límites de la cuenta).

---

## Escenario 5: Falla del servicio Amazon Rekognition

**¿Qué pasa si Amazon Rekognition está temporalmente no disponible?**

### Comportamiento esperado
boto3 lanza una excepción `EndpointConnectionError` o `ServiceUnavailableException`. El bloque `try/except` de Lambda la captura y devuelve un HTTP 500 con el mensaje de error específico.

### Mejora futura recomendada
Para un sistema de producción, implementaríamos una política de reintentos exponenciales usando la librería `tenacity` o el mecanismo nativo de boto3 `Config(retries={'max_attempts': 3})`.

---

## Resumen de Resiliencia

| Escenario | ¿Manejado? | Mecanismo |
|-----------|-----------|-----------|
| Imagen inválida/corrupta | ✅ Sí | `try/except` en Lambda |
| Sin etiquetas detectadas | ✅ Sí | `MinConfidence` + lista vacía |
| Timeout de Lambda | ✅ Sí | Timeout configurado en 30s |
| Alta concurrencia | ✅ Sí | Auto-escala nativa de Lambda |
| Falla de Rekognition | ✅ Parcial | `try/except` (sin reintentos automáticos) |

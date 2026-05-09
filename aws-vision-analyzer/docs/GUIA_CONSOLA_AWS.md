# Guía Personal: ¿Cómo demostrar tu proyecto en la Consola de AWS?

¡Qué onda! Esta guía es para ti. Si el profe te dice: *"A ver, demuéstrame que esto está en AWS y no en tu compu"*, sigue estos pasos.

---

## 1. Entrar a la Consola
1.  Abre tu **AWS Academy Learner Lab**.
2.  Clic en el botón **AWS** (el que tiene el círculo verde).

---

## 2. Mostrar la Función Lambda (El Cerebro)
1.  En la barra de búsqueda de arriba, escribe **Lambda**.
2.  Busca la función llamada **`AnalyzeImageFunction`**.
3.  **Qué mostrar aquí:**
    *   Pestaña **Code:** Aquí puedes ver el código Python que subiste con el script.
    *   Pestaña **Configuration -> Permissions:** Muestra que estás usando el `LabRole`. Esto demuestra seguridad.
    *   Pestaña **Configuration -> Function URL:** (Aunque ahora usamos API Gateway, aquí es donde se ve el motor principal).

---

## 3. Mostrar el API Gateway (La Puerta)
1.  Busca **API Gateway** en la barra de búsqueda.
2.  Busca el API llamado **`aws-vision-analyzer-api`**.
3.  **Qué mostrar aquí:**
    *   Haz clic en **Routes**: Muestra que tienes la ruta `POST /analyze`.
    *   Haz clic en **Integrations**: Muestra que esa ruta está conectada directamente a tu función Lambda. ¡Esto es arquitectura pura!

---

## 4. La Prueba Definitiva: Los Logs (CloudWatch)
Si el profe es muy exigente, muéstrale los "recibos" de procesamiento:
1.  En la barra de búsqueda, escribe **CloudWatch**.
2.  En el menú izquierdo, ve a **Logs -> Log groups**.
3.  Busca el que dice `/aws/lambda/AnalyzeImageFunction`.
4.  Entra al último "Log stream" que aparezca.
5.  **¡Ahí verás los mensajes!** Verás cosas como: *"Iniciando análisis de imagen..."* y la lista de objetos que detectó.
    *   **Tip Pro:** Sube una imagen en tu app y luego refresca estos logs. Verás aparecer el registro en ese preciso instante. **Eso demuestra 100% que AWS está trabajando en vivo.**

---

## 5. El "Destroy" (Puntos Extra por Orden)
Si quieres verte como un profesional total, dile: 
*"Profe, y como buena práctica de arquitectura en la nube, al terminar mi exposición ejecutaré mi script `destroy.py` para eliminar todos los recursos y no desperdiciar el presupuesto de mi cuenta"*.

---

¡Mucho éxito en tu presentación! Tienes todo para dominar el tema. 😎🚀

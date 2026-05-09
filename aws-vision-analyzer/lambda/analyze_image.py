import json
import boto3
import base64

# Inicializamos el cliente de Rekognition
# boto3 ya viene preinstalado en el entorno de AWS Lambda, por lo que no es necesario subirlo.
rekognition_client = boto3.client('rekognition')

def lambda_handler(event, context):
    """
    Función principal de AWS Lambda.
    Recibe una imagen en base64 desde el Frontend (a través de Lambda Function URL o API Gateway),
    la envía a Amazon Rekognition y devuelve las etiquetas detectadas.
    """
    print("Iniciando análisis de imagen...")
    
    try:
        # 1. Extraer el cuerpo de la petición (la imagen en base64 enviada desde el frontend)
        # Manejamos casos donde el body venga como string JSON o directamente.
        if 'body' in event:
            body = json.loads(event['body']) if isinstance(event['body'], str) else event['body']
            image_base64 = body.get('image')
        else:
            return _build_response(400, {"error": "No se encontró el cuerpo de la petición."})

        if not image_base64:
             return _build_response(400, {"error": "No se proporcionó ninguna imagen en la petición."})

        # 2. Decodificar la imagen base64 a bytes (formato que requiere Rekognition)
        # Generalmente, el frontend envía "data:image/jpeg;base64,/9j/4AAQSk..."
        # Debemos quitar el encabezado para quedarnos solo con la data pura.
        if "," in image_base64:
            image_base64 = image_base64.split(",")[1]
            
        image_bytes = base64.b64decode(image_base64)

        # 3. Llamar al servicio Amazon Rekognition
        # Usamos detect_labels que identifica objetos, escenas y conceptos.
        response = rekognition_client.detect_labels(
            Image={
                'Bytes': image_bytes
            },
            MaxLabels=10,        # Máximo de etiquetas a devolver
            MinConfidence=75.0   # Solo resultados con más del 75% de seguridad
        )

        # 4. Formatear la respuesta de forma limpia para nuestro Frontend
        detected_labels = []
        for label in response['Labels']:
            detected_labels.append({
                "Name": label['Name'],
                "Confidence": round(label['Confidence'], 2),
                "Instances": label.get('Instances', [])
            })
            
        print(f"Se detectaron {len(detected_labels)} etiquetas con éxito.")

        # 5. Devolver el JSON exitoso al Frontend
        return _build_response(200, {
            "message": "Análisis completado exitosamente",
            "labels": detected_labels
        })

    except Exception as e:
        print(f"Error procesando la imagen: {str(e)}")
        # En caso de error, devolvemos un error 500 elegante
        return _build_response(500, {"error": "Error interno del servidor procesando la imagen.", "details": str(e)})


def _build_response(status_code, body):
    """
    Función auxiliar para construir la respuesta HTTP estandarizada.
    Incluye los headers CORS necesarios para que el navegador no bloquee la petición.
    """
    return {
        'statusCode': status_code,
        'headers': {
            'Access-Control-Allow-Origin': '*', # Permitir a cualquier dominio acceder (ideal para pruebas locales)
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'OPTIONS,POST,GET'
        },
        'body': json.dumps(body)
    }

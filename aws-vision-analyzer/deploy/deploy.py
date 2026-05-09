"""
=============================================================
 AWS Vision Analyzer - Script de Despliegue Automático
=============================================================
 Autor: Proyecto Final - Computación en la Nube
 Descripción: Este script construye TODA la infraestructura AWS
              automáticamente usando boto3 (SDK de Python).
              No es necesario dar ningún clic en la consola de AWS.

 Servicios que crea:
   - AWS Lambda (con código Python para análisis de imágenes)
   - Amazon API Gateway HTTP API (endpoint HTTPS público con CORS)
   - Permisos IAM entre API Gateway y Lambda

 Uso:
   1. Configura tus credenciales de AWS Academy (ver README)
   2. Ejecuta: python deploy/deploy.py
=============================================================
"""
#este es para No crear infraestructura con clics (Script de automatización) xd

import boto3
import json
import zipfile
import os
import sys
import time
import re

# ─────────────────────────────────────────────────────────────
# CONFIGURACIÓN — Modifica estos valores si es necesario
# ─────────────────────────────────────────────────────────────
FUNCTION_NAME     = "AnalyzeImageFunction"
API_NAME          = "aws-vision-analyzer-api"
FUNCTION_RUNTIME  = "python3.12"
FUNCTION_HANDLER  = "analyze_image.lambda_handler"
FUNCTION_TIMEOUT  = 30    # segundos
FUNCTION_MEMORY   = 256   # MB
LAMBDA_CODE_PATH  = os.path.join(os.path.dirname(__file__), "..", "lambda", "analyze_image.py")
ZIP_OUTPUT_PATH   = os.path.join(os.path.dirname(__file__), "function.zip")
AWS_REGION        = "us-east-1"


def get_account_id(session):
    """Obtiene el ID de cuenta AWS de forma dinámica usando STS."""
    sts = session.client("sts")
    identity = sts.get_caller_identity()
    account_id = identity["Account"]
    print(f"  ✔ Account ID detectado: {account_id}")
    return account_id


def create_deployment_zip(source_path, output_path):
    """
    Crea un archivo .zip con el código Lambda listo para subir a AWS.
    Lambda requiere el código en formato ZIP.
    """
    print(f"\n[1/4] Empaquetando código Lambda...")
    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(source_path, arcname="analyze_image.py")
    size_kb = os.path.getsize(output_path) / 1024
    print(f"  ✔ ZIP creado: {output_path} ({size_kb:.1f} KB)")


def create_or_update_lambda(lambda_client, role_arn, zip_path):
    """
    Crea la función Lambda si no existe.
    Si ya existe, actualiza su código (para re-despliegues).
    """
    print(f"\n[2/4] Desplegando función Lambda '{FUNCTION_NAME}'...")

    with open(zip_path, "rb") as f:
        zip_bytes = f.read()

    try:
        lambda_client.get_function(FunctionName=FUNCTION_NAME)
        function_exists = True
        print(f"  ℹ La función ya existe. Actualizando código...")
    except lambda_client.exceptions.ResourceNotFoundException:
        function_exists = False
        print(f"  ℹ Función no encontrada. Creando nueva...")

    if function_exists:
        response = lambda_client.update_function_code(
            FunctionName=FUNCTION_NAME,
            ZipFile=zip_bytes,
            Publish=True
        )
        function_arn = response["FunctionArn"].rsplit(":", 1)[0]  # ARN sin versión
    else:
        response = lambda_client.create_function(
            FunctionName=FUNCTION_NAME,
            Runtime=FUNCTION_RUNTIME,
            Role=role_arn,
            Handler=FUNCTION_HANDLER,
            Code={"ZipFile": zip_bytes},
            Description="Analiza imágenes con Amazon Rekognition (Proyecto Final)",
            Timeout=FUNCTION_TIMEOUT,
            MemorySize=FUNCTION_MEMORY,
            Publish=True,
            Environment={
                "Variables": {
                    "MAX_LABELS": "10",
                    "MIN_CONFIDENCE": "75"
                }
            }
        )
        function_arn = response["FunctionArn"]

    # Obtener el ARN base (sin versión numérica)
    base_arn = lambda_client.get_function(FunctionName=FUNCTION_NAME)["Configuration"]["FunctionArn"]
    print(f"  ✔ Función desplegada: {base_arn}")

    print(f"  ⏳ Esperando que Lambda esté lista...")
    waiter = lambda_client.get_waiter("function_active")
    waiter.wait(FunctionName=FUNCTION_NAME)
    print(f"  ✔ Lambda activa y lista.")

    return base_arn


def create_api_gateway(apigw_client, lambda_client, function_arn, account_id):
    """
    Crea un API Gateway HTTP API conectado a Lambda.
    Esta es la forma estándar y compatible con AWS Academy Learner Lab
    para exponer una función Lambda vía HTTPS con CORS habilitado.
    """
    print(f"\n[3/4] Configurando Amazon API Gateway...")

    # Verificar si ya existe un API con el mismo nombre y eliminarlo
    existing_apis = apigw_client.get_apis().get("Items", [])
    for api in existing_apis:
        if api["Name"] == API_NAME:
            apigw_client.delete_api(ApiId=api["ApiId"])
            print(f"  ℹ API anterior encontrado. Eliminando y recreando...")
            time.sleep(3)
            break

    # 1. Crear el HTTP API con CORS configurado
    api_response = apigw_client.create_api(
        Name=API_NAME,
        ProtocolType="HTTP",
        CorsConfiguration={
            "AllowOrigins": ["*"],
            "AllowMethods": ["POST", "GET", "OPTIONS"],
            "AllowHeaders": ["content-type", "x-amz-date", "authorization"],
            "MaxAge": 86400
        }
    )
    api_id = api_response["ApiId"]
    print(f"  ✔ HTTP API creado: {api_id}")

    # 2. Crear la integración Lambda (AWS_PROXY = Lambda maneja todo el request/response)
    integration_response = apigw_client.create_integration(
        ApiId=api_id,
        IntegrationType="AWS_PROXY",
        IntegrationUri=function_arn,
        PayloadFormatVersion="2.0"
    )
    integration_id = integration_response["IntegrationId"]
    print(f"  ✔ Integración Lambda configurada.")

    # 3. Crear la ruta POST /analyze
    apigw_client.create_route(
        ApiId=api_id,
        RouteKey="POST /analyze",
        Target=f"integrations/{integration_id}"
    )
    print(f"  ✔ Ruta POST /analyze creada.")

    # 4. Crear el stage $default con auto-deploy
    apigw_client.create_stage(
        ApiId=api_id,
        StageName="$default",
        AutoDeploy=True
    )
    print(f"  ✔ Stage de despliegue configurado.")

    # 5. Dar permiso a API Gateway para invocar Lambda
    try:
        lambda_client.remove_permission(
            FunctionName=FUNCTION_NAME,
            StatementId="APIGatewayInvoke"
        )
    except Exception:
        pass

    lambda_client.add_permission(
        FunctionName=FUNCTION_NAME,
        StatementId="APIGatewayInvoke",
        Action="lambda:InvokeFunction",
        Principal="apigateway.amazonaws.com",
        SourceArn=f"arn:aws:execute-api:{AWS_REGION}:{account_id}:{api_id}/*/*/analyze"
    )
    print(f"  ✔ Permisos API Gateway → Lambda configurados.")

    # La URL final del endpoint
    endpoint_url = f"https://{api_id}.execute-api.{AWS_REGION}.amazonaws.com/analyze"
    print(f"  ✔ Endpoint URL: {endpoint_url}")
    return endpoint_url


def update_frontend_config(api_url):
    """
    Actualiza automáticamente el archivo app.js del frontend
    con la URL real del API Gateway.
    """
    print(f"\n[4/4] Actualizando configuración del Frontend...")

    app_js_path = os.path.join(os.path.dirname(__file__), "..", "frontend", "app.js")

    with open(app_js_path, "r", encoding="utf-8") as f:
        content = f.read()

    new_content = re.sub(
        r'const LAMBDA_API_URL = ".*?";',
        f'const LAMBDA_API_URL = "{api_url}";',
        content
    )

    with open(app_js_path, "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"  ✔ frontend/app.js actualizado con la URL del API Gateway.")


def main():
    print("=" * 60)
    print("  AWS Vision Analyzer — Despliegue Automático")
    print("=" * 60)
    print("  Iniciando conexión con AWS...")

    session = boto3.Session(region_name=AWS_REGION)
    lambda_client = session.client("lambda")
    apigw_client  = session.client("apigatewayv2")

    account_id = get_account_id(session)
    lab_role_arn = f"arn:aws:iam::{account_id}:role/LabRole"
    print(f"  ✔ Usando rol IAM: {lab_role_arn}")

    if not os.path.exists(LAMBDA_CODE_PATH):
        print(f"\n❌ ERROR: No se encontró el código Lambda en: {LAMBDA_CODE_PATH}")
        sys.exit(1)

    try:
        create_deployment_zip(LAMBDA_CODE_PATH, ZIP_OUTPUT_PATH)
        function_arn = create_or_update_lambda(lambda_client, lab_role_arn, ZIP_OUTPUT_PATH)
        api_url = create_api_gateway(apigw_client, lambda_client, function_arn, account_id)
        update_frontend_config(api_url)

        if os.path.exists(ZIP_OUTPUT_PATH):
            os.remove(ZIP_OUTPUT_PATH)

        print("\n" + "=" * 60)
        print("  ✅ DESPLIEGUE COMPLETADO EXITOSAMENTE")
        print("=" * 60)
        print(f"\n  📡 API Gateway Endpoint:")
        print(f"     {api_url}")
        print(f"\n  🎨 El frontend/app.js fue actualizado automáticamente.")
        print(f"  🚀 Abre frontend/index.html con Live Server en VS Code para probar.")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ ERROR durante el despliegue: {str(e)}")
        if os.path.exists(ZIP_OUTPUT_PATH):
            os.remove(ZIP_OUTPUT_PATH)
        sys.exit(1)


if __name__ == "__main__":
    main()

"""
=============================================================
 AWS Vision Analyzer - Script de Limpieza (Destroy)
=============================================================
 Descripción: Elimina todos los recursos AWS creados por deploy.py
              Útil para evitar costos innecesarios al terminar el proyecto.

 Uso:
   python deploy/destroy.py
=============================================================
"""

import boto3
import sys

FUNCTION_NAME = "AnalyzeImageFunction"
AWS_REGION    = "us-east-1"


def main():
    print("=" * 60)
    print("  AWS Vision Analyzer — Limpieza de Recursos (Destroy)")
    print("=" * 60)
    print("\n⚠️  ATENCIÓN: Esto eliminará todos los recursos de AWS.")
    confirm = input("  ¿Estás seguro? Escribe 'si' para continuar: ").strip().lower()
    if confirm != "si":
        print("  Operación cancelada.")
        sys.exit(0)

    session = boto3.Session(region_name=AWS_REGION)
    lambda_client = session.client("lambda")

    # 1. Eliminar Function URL
    print(f"\n[1/2] Eliminando Lambda Function URL...")
    try:
        lambda_client.delete_function_url_config(FunctionName=FUNCTION_NAME)
        print(f"  ✔ Function URL eliminada.")
    except Exception as e:
        print(f"  ℹ No se encontró Function URL o ya fue eliminada: {e}")

    # 2. Eliminar función Lambda
    print(f"\n[2/2] Eliminando función Lambda '{FUNCTION_NAME}'...")
    try:
        lambda_client.delete_function(FunctionName=FUNCTION_NAME)
        print(f"  ✔ Función Lambda eliminada.")
    except Exception as e:
        print(f"  ℹ No se encontró la función o ya fue eliminada: {e}")

    print("\n✅ Limpieza completada.")
    print("=" * 60)


if __name__ == "__main__":
    main()

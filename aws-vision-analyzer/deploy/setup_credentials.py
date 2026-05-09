"""
=============================================================
 AWS Vision Analyzer - Configuración de Credenciales AWS
=============================================================
 INSTRUCCIONES PARA AWS ACADEMY LEARNER LAB:
 
 1. En tu Learner Lab, haz clic en "AWS Details"
 2. Copia los valores de:
    - AWS Access Key ID
    - AWS Secret Access Key
    - AWS Session Token
 3. Pégalos abajo entre las comillas y guarda el archivo.
 4. Ejecuta: python deploy/setup_credentials.py
    Esto configura las credenciales en tu máquina automáticamente.
=============================================================
"""

import configparser
import os
import sys

# ─────────────────────────────────────────────────────────────
# ⚠️ RELLENA ESTOS VALORES CON LOS DE TU LEARNER LAB
# ─────────────────────────────────────────────────────────────
AWS_ACCESS_KEY_ID     = "tuyas"
AWS_SECRET_ACCESS_KEY = "tuyas"
AWS_SESSION_TOKEN     = "tus credenciales"
AWS_REGION            = "us-east-1"
# ─────────────────────────────────────────────────────────────


def main():
    if "PEGA_AQUI" in AWS_ACCESS_KEY_ID:
        print("❌ ERROR: Debes rellenar las credenciales en este archivo antes de ejecutarlo.")
        print("   Abre deploy/setup_credentials.py y pega tus credenciales de AWS Academy.")
        sys.exit(1)

    # Directorio de credenciales de AWS en Windows
    aws_dir = os.path.join(os.path.expanduser("~"), ".aws")
    credentials_path = os.path.join(aws_dir, "credentials")
    config_path = os.path.join(aws_dir, "config")

    # Crear directorio .aws si no existe
    os.makedirs(aws_dir, exist_ok=True)

    # Escribir archivo de credenciales
    credentials = configparser.ConfigParser()
    credentials["default"] = {
        "aws_access_key_id": AWS_ACCESS_KEY_ID,
        "aws_secret_access_key": AWS_SECRET_ACCESS_KEY,
        "aws_session_token": AWS_SESSION_TOKEN,
    }
    with open(credentials_path, "w") as f:
        credentials.write(f)

    # Escribir archivo de configuración de región
    config = configparser.ConfigParser()
    config["default"] = {
        "region": AWS_REGION,
        "output": "json"
    }
    with open(config_path, "w") as f:
        config.write(f)

    print("=" * 60)
    print("  ✅ Credenciales configuradas exitosamente.")
    print(f"  📁 Guardadas en: {aws_dir}")
    print("=" * 60)
    print("\n  Ahora puedes ejecutar el despliegue:")
    print("  > python deploy/deploy.py")
    print("=" * 60)

    # Limpiar las credenciales del archivo fuente por seguridad
    print("\n  ⚠️  Por seguridad, borra las credenciales de este archivo")
    print("      después de ejecutarlo (o no lo subas a GitHub).")


if __name__ == "__main__":
    main()

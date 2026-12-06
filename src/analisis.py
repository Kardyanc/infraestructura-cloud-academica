from pathlib import Path
from io import BytesIO
import os

import boto3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "outputs"

# Datos almacenados en Amazon S3
S3_BUCKET = os.getenv("S3_BUCKET", "uide-g05-cloud-lab-2026")
S3_KEY = os.getenv(
    "S3_KEY",
    "lab=semana1/rendimiento_academico.csv"
)

REQUIRED_COLUMNS = [
    "periodo",
    "carrera",
    "estudiantes_matriculados",
    "asignaturas_inscritas",
    "asignaturas_aprobadas",
    "promedio_general",
    "estado_permanencia"
]


def load_data_from_s3():
    print(f"Leyendo datos desde S3: s3://{S3_BUCKET}/{S3_KEY}")

    s3 = boto3.client("s3")
    response = s3.get_object(Bucket=S3_BUCKET, Key=S3_KEY)

    return pd.read_csv(BytesIO(response["Body"].read()))


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = load_data_from_s3()

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Faltan columnas requeridas: {missing}")

    if (df["asignaturas_inscritas"] <= 0).any():
        raise ValueError("Hay registros con asignaturas inscritas no válidas.")

    if (df["asignaturas_aprobadas"] > df["asignaturas_inscritas"]).any():
        raise ValueError("Hay registros donde las aprobadas superan las inscritas.")

    promedio_carrera = (
        df.groupby("carrera", as_index=False)["promedio_general"]
        .mean()
        .rename(columns={"promedio_general": "promedio_general_carrera"})
    )

    aprobacion_periodo = (
        df.groupby("periodo", as_index=False)
        .agg(
            asignaturas_inscritas=("asignaturas_inscritas", "sum"),
            asignaturas_aprobadas=("asignaturas_aprobadas", "sum")
        )
    )

    aprobacion_periodo["tasa_aprobacion_pct"] = (
        aprobacion_periodo["asignaturas_aprobadas"]
        / aprobacion_periodo["asignaturas_inscritas"] * 100
    ).round(2)

    p1 = OUTPUT_DIR / "promedio_por_carrera.csv"
    p2 = OUTPUT_DIR / "tasa_aprobacion_por_periodo.csv"

    promedio_carrera.to_csv(p1, index=False)
    aprobacion_periodo.to_csv(p2, index=False)

    print("\nANÁLISIS FINALIZADO CORRECTAMENTE")
    print("\nPromedio general por carrera:")
    print(promedio_carrera.to_string(index=False))

    print("\nTasa de aprobación por periodo:")
    print(aprobacion_periodo.to_string(index=False))

    print(f"\nResultados guardados en: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()

# Infraestructura Cloud Reproducible para Analítica Académica

## Descripción

Proyecto académico desarrollado para implementar una infraestructura cloud reproducible orientada al análisis de rendimiento académico, utilizando servicios de Amazon Web Services (AWS), Python y Docker.

El proyecto utiliza datos completamente simulados correspondientes al caso de la Universidad Andina del Pacífico. Su objetivo es procesar información académica y generar indicadores que permitan analizar el promedio general por carrera y la tasa de aprobación por periodo académico.

## Arquitectura implementada

La solución utiliza los siguientes servicios y tecnologías:

- **Amazon EC2:** instancia Ubuntu Server 24.04 utilizada como entorno de cómputo para ejecutar Docker y procesar los datos.
- **Amazon S3:** almacenamiento de objetos donde se encuentra el archivo `rendimiento_academico.csv`.
- **Amazon VPC:** red virtual que permite organizar y controlar la conectividad de los recursos.
- **AWS IAM:** rol asociado a EC2 para permitir el acceso controlado al bucket S3 sin almacenar credenciales estáticas.
- **Docker:** contenedor que proporciona un entorno reproducible para ejecutar el análisis.
- **Python y Pandas:** herramientas utilizadas para validar, procesar y generar los indicadores académicos.

## Estructura del proyecto

```text
infraestructura-cloud-academica/
│
├── data/
│   └── rendimiento_academico.csv
│
├── notebooks/
│   ├── analisis_infraestructura_cloud.ipynb
│   └── analisis_infraestructura_cloud_ejecutado.ipynb
│
├── outputs/
│   ├── promedio_por_carrera.csv
│   └── tasa_aprobacion_por_periodo.csv
│
├── src/
│   └── analisis.py
│
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md
```

## Ejecución del análisis

El proyecto permite ejecutar el análisis mediante Python y Docker.

### Ejecución con Python

Requiere Python 3.11 o compatible.

```bash
pip install -r requirements.txt
```

El notebook utiliza una copia local del dataset para desarrollar y comprobar el análisis.

Para ejecutar el script de procesamiento desde S3 se requiere configurar el acceso mediante un rol IAM autorizado.

### Ejecución con Docker

Construir la imagen:

```bash
docker build -t analitica-academica .
```

Ejecutar el contenedor en EC2:

```bash
sudo docker run --rm --network host \
  -e AWS_DEFAULT_REGION=us-east-2 \
  -e S3_BUCKET=uide-g05-cloud-lab-2026 \
  -e S3_KEY=lab=semana1/rendimiento_academico.csv \
  -v "$(pwd)/outputs:/app/outputs" \
  analitica-academica
```

El contenedor obtiene el dataset directamente desde Amazon S3 mediante el rol IAM asociado a la instancia EC2 y guarda los resultados en el directorio `outputs/`.

## Resultados generados

El procesamiento genera dos archivos CSV:

1. `promedio_por_carrera.csv`: contiene el promedio general de calificaciones agrupado por carrera.
2. `tasa_aprobacion_por_periodo.csv`: presenta el total de asignaturas inscritas, asignaturas aprobadas y el porcentaje de aprobación por periodo académico.

La ejecución se validó tanto mediante el notebook como mediante Docker en la instancia EC2.

## Seguridad

Se aplicaron las siguientes medidas:

- Acceso privado al bucket S3 mediante políticas IAM.
- Uso de un rol IAM asociado a EC2 para evitar credenciales estáticas.
- Bloqueo del acceso público al bucket S3.
- Cifrado del almacenamiento mediante SSE-S3.
- Restricción del acceso SSH mediante el grupo de seguridad.
- Exclusión de archivos sensibles, como llaves `.pem`, mediante `.gitignore`.

## Costos y escalabilidad

Amazon S3 permite mantener los datos almacenados sin necesidad de mantener una instancia de cómputo activa permanentemente.

La instancia EC2 puede iniciarse únicamente cuando se requiera ejecutar el análisis y detenerse al finalizar, reduciendo los costos asociados al cómputo.

Si el volumen de información aumenta, se podría ampliar la capacidad de procesamiento de EC2 o evaluar servicios administrados de analítica en AWS.

## Consideraciones

Los datos utilizados son ficticios y no contienen información personal real. En un escenario productivo sería necesario implementar controles adicionales de protección de datos, auditoría, monitoreo y gestión de accesos.

## Repositorio

Proyecto académico desarrollado como parte de la asignatura de Cloud Computing.

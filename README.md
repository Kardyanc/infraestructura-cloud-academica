# Infraestructura Cloud Reproducible para Analítica Académica

Proyecto académico con datos completamente simulados para el caso de la Universidad Andina del Pacífico.

## Estructura
- `data/rendimiento_academico.csv`: datos académicos ficticios.
- `notebooks/analisis_infraestructura_cloud.ipynb`: notebook de análisis.
- `src/analisis.py`: ejecución reproducible desde Python/Docker.
- `outputs/`: indicadores generados.
- `cloud_storage/`: simulación local de Azure Blob Storage.
- `Dockerfile` y `requirements.txt`: entorno reproducible.

## Ejecutar localmente
Requiere Python 3.11 o compatible.

```bash
pip install -r requirements.txt
python src/analisis.py
```

Para abrir el notebook:
```bash
jupyter lab
```

## Ejecutar con Docker
Desde la carpeta raíz del proyecto:

```bash
docker build -t analitica-academica .
docker run --rm -v "${PWD}/outputs:/app/outputs" -v "${PWD}/cloud_storage:/app/cloud_storage" analitica-academica
```

En PowerShell de Windows también puedes usar:
```powershell
docker build -t analitica-academica .
docker run --rm -v "${PWD}/outputs:/app/outputs" -v "${PWD}/cloud_storage:/app/cloud_storage" analitica-academica
```

## Alcance cloud
La solución propone Azure Virtual Machines para cómputo, Azure Blob Storage para almacenamiento de objetos y Azure Virtual Network para conectividad. En esta práctica el almacenamiento se simula con una carpeta local; no se crean recursos ni se incurre en costos de Azure.

## Seguridad
No se incluyen credenciales. En un despliegue real se recomienda identidad administrada, acceso de mínimo privilegio, contenedores privados, cifrado y gestión segura de secretos.

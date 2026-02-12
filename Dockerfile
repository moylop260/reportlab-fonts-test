# Dockerfile
# ARG define la versión base de la imagen de Python (por defecto 3.10 si no se especifica)
ARG PYTHON_VERSION=3.10
FROM python:${PYTHON_VERSION}-slim

# Argumentos para las versiones de librerías
ARG RL_VERSION
ARG PIL_VERSION

# Evita que Python escriba archivos .pyc y habilita logs en tiempo real
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 CFLAGS="-Wno-error=incompatible-pointer-types"

# Instalar dependencias del sistema para pycairo y rlPyCairo
# gcc, libcairo2-dev y pkg-config son esenciales para compilar cairo
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    libcairo2-dev \
    libfreetype6-dev \
    libjpeg-dev \
    pkg-config \
    python3-dev \
    python3-renderpm \
    && rm -rf /var/lib/apt/lists/*

# Actualizar pip para evitar problemas con wheels en versiones antiguas
RUN pip install --upgrade pip

# Instalar las librerías solicitadas
# Se instalan rlPyCairo y pycairo junto con las versiones especificas de RL y Pillow
RUN pip install \
    reportlab==${RL_VERSION} \
    Pillow==${PIL_VERSION}

RUN pip install \
    "rlPyCairo ; python_version >= '3.8'" \
    "pycairo ; python_version >= '3.8'"


# Copiar el script de verificación
COPY check_fonts.py .

# El comando por defecto ejecuta la verificación
CMD ["python", "check_fonts.py"]

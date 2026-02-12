#!/bin/bash

# Función para construir y correr el test
run_test() {
    PY_VER=$1
    RL_VER=$2
    PIL_VER=$3
    
    echo "=================================================================="
    echo "Testing: Python $PY_VER | ReportLab $RL_VER | Pillow $PIL_VER"
    echo "=================================================================="
    
    # Construir la imagen con los argumentos específicos
    docker build -t rl-test-$PY_VER-$RL_VER \
        --build-arg PYTHON_VERSION=$PY_VER \
        --build-arg RL_VERSION=$RL_VER \
        --build-arg PIL_VERSION=$PIL_VER \
        -f Dockerfile .
        
    if [ $? -eq 0 ]; then
        # Si la construcción es exitosa, correr el script de chequeo
        docker run --rm rl-test-$PY_VER-$RL_VER
    else
        echo "❌ BUILD FAILED for Python $PY_VER with ReportLab $RL_VER"
    fi
}

# odoo v12.0
run_test "3.6" "3.3.0" "4.0.0"

# --- CASO 1: Python Antiguo (3.8) ---
# ReportLab: 3.5.55 (según tus reglas)
# Pillow: 9.0.1 (para <= 3.10)
run_test "3.8" "3.5.55" "9.0.1"

# --- CASO 2: Python Legacy (3.9) ---
# ReportLab: 3.5.59 (Bullseye, incompatible con Pillow antiguo, probamos con 9.0.1)
run_test "3.9" "3.5.59" "9.0.1"

# --- CASO 3: Python 3.10 (El punto de conflicto) ---
# Aquí pediste probar varias versiones de ReportLab para <= 3.10
# Prueba A: ReportLab 3.6.8
## run_test "3.10" "3.6.8" "9.0.1"
# Prueba B: ReportLab 3.5.59 (Bullseye)
run_test "3.10" "3.5.59" "9.0.1"

# --- CASO 4: Python 3.11 (Intermedio) ---
# ReportLab: 3.6.12 ( > 3.10 y < 3.12)
# Pillow: 9.4.0 ( > 3.10 y < 3.12)
run_test "3.11" "3.6.12" "9.4.0"

# --- CASO 5: Python 3.12 (Noble) ---
# ReportLab: 4.1.0 ( >= 3.12)
# Pillow: 10.2.0 ( >= 3.12 y < 3.13)
run_test "3.12" "4.1.0" "10.2.0"

# --- CASO 6: Python 3.13 (Bleeding Edge) ---
# ReportLab: 4.1.0 ( >= 3.12)
# Pillow: 11.1.0 ( >= 3.13)
run_test "3.13" "4.1.0" "11.1.0"

# Traductor de Señas – Python + MediaPipe

Este proyecto implementa un traductor básico de señas utilizando **MediaPipe Tasks**, **OpenCV** y **Python 3.10**.  
Permite reconocer:

- Letras del abecedario (letras.py)
- Números mediante conteo de dedos (numeros.py)
- Frases básicas como “Bien”, “Mal”, “Te quiero” y “¿Qué hora es?” (frases.py)

Incluye una interfaz gráfica simple hecha con **Tkinter** para seleccionar cada módulo.

---

## 📦 Requisitos

El proyecto utiliza un entorno virtual y requiere instalar las siguientes dependencias:

mediapipe==0.10.33
opencv-python
numpy

El archivo `hand_landmarker.task` debe estar en la carpeta raíz del proyecto.

---

## 🛠 Instalación

### 1. Crear entorno virtual

En PowerShell: python -m venv venv310

### 2. Activar entorno virtual

PowerShell:

venv310\Scripts\activate

Git Bash (si usás MINGW64): source venv310/Scripts/activate

### 3. Instalar dependencias

pip install -r requerimientos.txt

## ▶️ Ejecución del proyecto

Una vez activado el entorno virtual, ejecutar:

python main.py

Esto abrirá una ventana con tres botones:

- **Letras**
- **Números**
- **Frases**

Cada uno abre la cámara y ejecuta su módulo correspondiente.

---

## 📁 Estructura del proyecto

traductor_senas/
│
├── main.py
├── letras.py
├── numeros.py
├── frases.py
├── hand_landmarker.task
├── requerimientos.txt
├── venv310/
└── README.md


## 🧠 Modelo utilizado

El archivo `hand_landmarker.task` proviene de MediaPipe y permite detectar 21 puntos clave de la mano en tiempo real.
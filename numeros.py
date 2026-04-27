import cv2
import numpy as np

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from mediapipe import Image as mpImage
from mediapipe import ImageFormat


# -----------------------------
# Función para contar dedos
# -----------------------------
def contar_dedos(landmarks_px):
    dedos_arriba = 0

    # IDs de tips: pulgar, índice, medio, anular, meñique
    tips = [4, 8, 12, 16, 20]

    # Para índice, medio, anular, meñique:
    for tip_id in [8, 12, 16, 20]:
        pip_id = tip_id - 2
        if landmarks_px[tip_id][1] < landmarks_px[pip_id][1]:
            dedos_arriba += 1

    return dedos_arriba


# -----------------------------
# Función principal
# -----------------------------
def run_numeros():
    # Cargar modelo
    base_options = python.BaseOptions(
        model_asset_path='hand_landmarker.task'
    )
    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        num_hands=1,
        min_hand_detection_confidence=0.7,
        min_hand_presence_confidence=0.7,
        min_tracking_confidence=0.7
    )
    detector = vision.HandLandmarker.create_from_options(options)

    cap = cv2.VideoCapture(0)
    cap.set(3, 1280)
    cap.set(4, 720)

    while True:
        success, frame = cap.read()
        if not success:
            continue

        # Convertir a RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Crear imagen para MediaPipe (API correcta para 0.10.33)
        mp_image = mpImage(image_format=ImageFormat.SRGB, data=rgb)

        # Detectar manos
        result = detector.detect(mp_image)

        if result.hand_landmarks:
            hand = result.hand_landmarks[0]  # 21 puntos

            h, w, _ = frame.shape

            # Convertir landmarks a píxeles
            landmarks_px = []
            for lm in hand:
                x = int(lm.x * w)
                y = int(lm.y * h)
                landmarks_px.append((x, y))

                # Dibujar puntos
                cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

            # Contar dedos
            dedos = contar_dedos(landmarks_px)

            cv2.putText(frame, str(dedos), (10, 70),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        3, (0, 255, 0), 3, cv2.LINE_AA)

        cv2.imshow("Conteo de Dedos", frame)
        if cv2.waitKey(5) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

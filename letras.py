import cv2
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


def run_letras():
    # Cargar el modelo de MediaPipe Tasks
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

        # Crear objeto MP Image
        mp_image = mp_image = vision.Image(
            image_format=vision.ImageFormat.SRGB, data=rgb)

        # Procesar
        result = detector.detect(mp_image)

        if result.hand_landmarks:
            hand = result.hand_landmarks[0]  # 21 puntos

            # Obtener pulgar e índice
            thumb_tip = hand[4]
            index_tip = hand[8]

            # Convertir a píxeles
            h, w, _ = frame.shape
            t = np.array([thumb_tip.x * w, thumb_tip.y * h])
            i = np.array([index_tip.x * w, index_tip.y * h])

            # Distancia euclidiana
            distance = np.linalg.norm(t - i)

            if distance < 40:
                cv2.putText(frame, 'A', (10, 70),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            3, (0, 255, 0), 3, cv2.LINE_AA)

            # Dibujar puntos
            for lm in hand:
                cx, cy = int(lm.x * w), int(lm.y * h)
                cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)

        cv2.imshow("Reconocimiento de Letras", frame)
        if cv2.waitKey(5) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

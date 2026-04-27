import cv2
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# -----------------------------------
# Función para calcular distancia
# -----------------------------------


def distancia_euclidiana(p1, p2):
    return ((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2) ** 0.5


# -----------------------------------
# Función principal
# -----------------------------------
def run_frases():
    # Cargar modelo
    base_options = python.BaseOptions(
        model_asset_path='hand_landmarker.task'
    )
    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        num_hands=2,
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

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = vision.Image(image_format=vision.ImageFormat.SRGB, data=rgb)

        result = detector.detect(mp_image)

        h, w, _ = frame.shape

        if result.hand_landmarks:
            manos = result.hand_landmarks
            handedness = result.handedness  # Left / Right

            # Convertir cada mano a píxeles
            manos_px = []
            for hand in manos:
                puntos = []
                for lm in hand:
                    x = int(lm.x * w)
                    y = int(lm.y * h)
                    puntos.append((x, y))
                    cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)
                manos_px.append(puntos)

            # -----------------------------
            # FRASES CON UNA MANO
            # -----------------------------
            for puntos in manos_px:
                thumb_tip = puntos[4]
                thumb_pip = puntos[2]
                index_tip = puntos[8]
                index_pip = puntos[6]
                middle_tip = puntos[12]
                ring_tip = puntos[16]
                pinky_tip = puntos[20]
                pinky_pip = puntos[18]

                # 👍 Bien
                if (thumb_pip[1] - thumb_tip[1] > 0 and
                    thumb_pip[1] - index_tip[1] < 0 and
                    thumb_pip[1] - middle_tip[1] < 0 and
                    thumb_pip[1] - ring_tip[1] < 0 and
                        thumb_pip[1] - pinky_tip[1] < 0):
                    cv2.putText(frame, 'Bien', (700, 150),
                                cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 6)

                # 👎 Mal
                elif (thumb_pip[1] - thumb_tip[1] < 0 and
                      thumb_pip[1] - index_tip[1] > 0 and
                      thumb_pip[1] - middle_tip[1] > 0 and
                      thumb_pip[1] - ring_tip[1] > 0 and
                      thumb_pip[1] - pinky_tip[1] > 0):
                    cv2.putText(frame, 'Mal', (700, 150),
                                cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 6)

                # 🤟 Te quiero
                elif (thumb_pip[1] - thumb_tip[1] > 0 and
                      index_pip[1] - index_tip[1] > 0 and
                      pinky_pip[1] - pinky_tip[1] > 0):
                    cv2.putText(frame, 'Te quiero', (700, 150),
                                cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 6)

            # -----------------------------
            # FRASE CON DOS MANOS
            # “¿Qué hora es?”
            # -----------------------------
            if len(manos_px) == 2:
                # Identificar izquierda y derecha
                mano_izq = None
                mano_der = None

                for i, info in enumerate(handedness):
                    label = info[0].category_name
                    if label == "Left":
                        mano_izq = manos_px[i]
                    else:
                        mano_der = manos_px[i]

                if mano_izq and mano_der:
                    index_left = mano_izq[8]
                    wrist_left = mano_izq[0]

                    # Si el índice izquierdo toca la muñeca derecha → “¿Qué hora es?”
                    if distancia_euclidiana(index_left, wrist_left) < 170:
                        cv2.putText(frame, 'Que hora es?', (700, 150),
                                    cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 6)

        cv2.imshow("Reconocimiento de Frases", frame)
        if cv2.waitKey(5) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

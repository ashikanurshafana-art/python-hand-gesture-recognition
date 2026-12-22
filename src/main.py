import os
import threading
import time
import warnings

import cv2
import mediapipe as mp
import pygame
from gtts import gTTS

warnings.filterwarnings("ignore")

mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands


def play_audio(text):
    """Memainkan suara menggunakan gTTS dan pygame."""
    filename = f"voice_{text.replace(' ', '_').lower()}.mp3"
    tts = gTTS(text=text, lang="id")
    tts.save(filename)

    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.quit()
    os.remove(filename)


def detect_gesture(landmarks):
    """Mendeteksi gesture tangan sederhana berdasarkan posisi landmark."""
    thumb_tip = landmarks.landmark[4].y
    index_tip = landmarks.landmark[8].y
    middle_tip = landmarks.landmark[12].y
    ring_tip = landmarks.landmark[16].y
    pinky_tip = landmarks.landmark[20].y

    thumb_base = landmarks.landmark[2].y
    index_base = landmarks.landmark[5].y

    # Gesture "Punten" -> tangan terbuka
    if (
        thumb_tip < thumb_base
        and index_tip < index_base
        and middle_tip < index_base
        and ring_tip < index_base
        and pinky_tip < index_base
    ):
        return "Punten"

    # Gesture "aing teh" -> jari telunjuk tegak
    if (
        index_tip < index_base
        and middle_tip > index_base
        and ring_tip > index_base
        and pinky_tip > index_base
    ):
        return "aing teh"

    # Gesture "Asikaa" -> tangan mengepal
    if (
        index_tip > index_base
        and middle_tip > index_base
        and ring_tip > index_base
        and pinky_tip > index_base
    ):
        return "Asikaa"

    # Gesture "hatur nuhun" -> telunjuk + kelingking
    if (
        index_tip < index_base
        and pinky_tip < index_base
        and middle_tip > index_base
        and ring_tip > index_base
    ):
        return "hatur nuhun"

    return None


def main():
    cap = cv2.VideoCapture(0)

    last_gesture = None
    last_time = 0

    gesture_colors = {
        "Punten": (255, 0, 0),       # Biru
        "aing teh": (0, 255, 0),     # Hijau
        "Asikaa": (0, 165, 255),     # Oranye
        "hatur nuhun": (255, 0, 255) # Ungu
    }

    with mp_hands.Hands(
        min_detection_confidence=0.7, min_tracking_confidence=0.7
    ) as hands:
        while True:
            ret, frame = cap.read()
            if not ret:
                continue

            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            result = hands.process(rgb_frame)

            gesture = None
            if result.multi_hand_landmarks:
                for hand_landmarks in result.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(
                        frame, hand_landmarks, mp_hands.HAND_CONNECTIONS
                    )
                    gesture = detect_gesture(hand_landmarks)

            if gesture:
                text = gesture
                color = gesture_colors.get(text, (255, 255, 255))
                font = cv2.FONT_HERSHEY_SIMPLEX

                x, y = 50, 80

                # Bayangan hitam tipis agar tetap terlihat
                cv2.putText(
                    frame, text, (x + 2, y + 2), font, 1.2, (0, 0, 0), 3, cv2.LINE_AA
                )
                # Teks utama dengan warna sesuai gesture
                cv2.putText(
                    frame, text, (x, y), font, 1.2, color, 2, cv2.LINE_AA
                )

                # Mainkan suara kalau gesture baru terdeteksi
                if gesture != last_gesture and time.time() - last_time > 2:
                    threading.Thread(target=play_audio, args=(text,)).start()
                    last_gesture = gesture
                    last_time = time.time()

            cv2.imshow("Hand Gesture Recognition", frame)

            # Tekan ESC untuk keluar
            if cv2.waitKey(1) & 0xFF == 27:
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

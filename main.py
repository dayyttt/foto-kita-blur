import cv2
import pygame

from camera import Camera
from gesture import GestureDetector
from effects import viral_effect

# ==========================
# Init
# ==========================

pygame.mixer.init()

effect_sound = pygame.mixer.Sound("assets/sound/kita_blur.mp3")
jokowi_sound = pygame.mixer.Sound("assets/sound/hidup-jokowi.mp3")

camera = Camera()
gesture = GestureDetector()

effect_strength = 0.0
effect_playing = False
jokowi_playing = False

UP_SPEED = 0.80
DOWN_SPEED = 0.60

# ==========================
# Main Loop
# ==========================

while True:

    ret, frame = camera.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    peace = gesture.peace(frame)
    fist = gesture.fist(frame)

    # -------------------------
    # Gesture
    # -------------------------

    if peace:

        effect_strength = min(effect_strength + UP_SPEED, 1.0)

        if not effect_playing:
            effect_sound.play()
            effect_playing = True

    else:

        effect_strength = max(effect_strength - DOWN_SPEED, 0.0)

        if effect_strength <= 0.05:

            effect_sound.stop()
            effect_playing = False
    
    if fist:

        if not jokowi_playing:
            jokowi_sound.play()
            jokowi_playing = True

        else:

            if jokowi_playing and not jokowi_sound.get_num_channels():
                jokowi_playing = False
    # -------------------------
    # Blur Effect
    # -------------------------

    if effect_strength > 0:

        frame = viral_effect(frame, effect_strength)

        alpha = effect_strength * 120

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (0, 0),
            (frame.shape[1], frame.shape[0]),
            (255, 255, 255),
            -1
        )

        frame = cv2.addWeighted(
            overlay,
            alpha / 255,
            frame,
            1 - alpha / 255,
            0
        )

        cv2.putText(
            frame,
            "VIRAL EFFECT",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    # -------------------------
    # Show
    # -------------------------

    cv2.imshow("Gesture Blur", frame)

    key = cv2.waitKey(1)

    if key == 27:
        break

# ==========================
# Exit
# ==========================

effect_sound.stop()

camera.release()

cv2.destroyAllWindows()

pygame.quit()
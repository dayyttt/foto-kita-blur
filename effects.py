import cv2
import numpy as np

def motion_blur(img, size):

    if size < 3:
        return img

    if size % 2 == 0:
        size += 1

    kernel = np.zeros((size, size), np.float32)

    kernel[size // 2, :] = np.ones(size)

    kernel /= size

    return cv2.filter2D(img, -1, kernel)


def radial_blur(img, strength=0.5):

    if strength <= 0:
        return img

    h, w = img.shape[:2]

    center = (w // 2, h // 2)

    out = np.zeros_like(img, np.float32)

    steps = 25

    for i in range(steps):

        scale = 1 + strength * (i / steps)

        M = cv2.getRotationMatrix2D(center, 0, scale)

        warped = cv2.warpAffine(img, M, (w, h))

        out += warped.astype(np.float32)

    out /= steps

    return np.clip(out, 0, 255).astype(np.uint8)


def gaussian_glow(img, amount=0.5):

    blur = cv2.GaussianBlur(img, (0, 0), 8)

    return cv2.addWeighted(img, 1.0, blur, amount, 0)


def glass_blur(img, strength=0.4):

    blur = cv2.GaussianBlur(img, (0, 0), 6)

    return cv2.addWeighted(img, 1-strength, blur, strength, 0)


def viral_effect(frame, progress):

    motion = int(15 + progress * 55)

    img = motion_blur(frame, motion)

    img = radial_blur(img, progress * 0.6)

    img = glass_blur(img, progress * 0.55)

    img = gaussian_glow(img, progress * 0.4)

    return img
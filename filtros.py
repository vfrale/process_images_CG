import cv2
import numpy as np


def aplicar_gaussiano(imagem):
    return cv2.GaussianBlur(imagem, (15, 15), 0)


def aplicar_mediana(imagem):
    return cv2.medianBlur(imagem, 9)


def aplicar_laplaciano(imagem):
    cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    lap = cv2.Laplacian(cinza, cv2.CV_64F)
    lap = np.clip(np.abs(lap), 0, 255).astype(np.uint8)
    return cv2.cvtColor(lap, cv2.COLOR_GRAY2BGR)


def aplicar_sobel(imagem):
    cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    sx = cv2.Sobel(cinza, cv2.CV_64F, 1, 0, ksize=5)
    sy = cv2.Sobel(cinza, cv2.CV_64F, 0, 1, ksize=5)
    mag = np.clip(np.sqrt(sx ** 2 + sy ** 2), 0, 255).astype(np.uint8)
    return cv2.cvtColor(mag, cv2.COLOR_GRAY2BGR)

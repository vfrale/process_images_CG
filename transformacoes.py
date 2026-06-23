import cv2
import numpy as np


def binarizar(imagem, limiar):
    # limiar: 0-100 mapeado para 0-255
    t = int(limiar * 2.55)
    cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    _, binaria = cv2.threshold(cinza, t, 255, cv2.THRESH_BINARY)
    return cv2.cvtColor(binaria, cv2.COLOR_GRAY2BGR)


def ajustar_brilho(imagem, valor):
    # valor: 0-100, 50 = sem alteração; <50 escurece, >50 clareia
    delta = int((valor - 50) * 2.55)
    resultado = np.clip(imagem.astype(np.int16) + delta, 0, 255).astype(np.uint8)
    return resultado


def ajustar_contraste(imagem, valor):
    # valor: 0-100, 50 = sem alteração
    # fator vai de 0.0 (sem contraste) até 3.0
    fator = valor / 50.0
    resultado = np.clip(128 + fator * (imagem.astype(np.int16) - 128), 0, 255).astype(np.uint8)
    return resultado


def inverter_cores(imagem):
    return cv2.bitwise_not(imagem)


def isolar_cor(imagem, cor_bgr, tolerancia=40):
    hsv = cv2.cvtColor(imagem, cv2.COLOR_BGR2HSV)
    cor_pixel = np.uint8([[cor_bgr]])
    cor_hsv = cv2.cvtColor(cor_pixel, cv2.COLOR_BGR2HSV)[0][0]
    h = int(cor_hsv[0])
    baixo = np.array([max(h - tolerancia, 0), 60, 60])
    alto = np.array([min(h + tolerancia, 179), 255, 255])
    mascara = cv2.inRange(hsv, baixo, alto)
    cinza = cv2.cvtColor(cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    resultado = np.where(mascara[:, :, np.newaxis] > 0, imagem, cinza)
    return resultado.astype(np.uint8)


def tons_de_cinza(imagem):
    cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(cinza, cv2.COLOR_GRAY2BGR)

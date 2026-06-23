import cv2
import numpy as np
from PIL import Image, ImageTk
import os


FORMATOS_SUPORTADOS = [
    ("Imagens", "*.png *.jpg *.jpeg *.bmp"),
    ("PNG", "*.png"),
    ("JPEG", "*.jpg *.jpeg"),
    ("BMP", "*.bmp"),
    ("Todos os arquivos", "*.*"),
]


def carregar_imagem(caminho):
    img = cv2.imread(caminho)
    if img is None:
        raise ValueError(f"Não foi possível carregar a imagem: {caminho}")
    return img


def salvar_imagem(imagem, caminho):
    cv2.imwrite(caminho, imagem)


def cv2_para_tk(imagem_bgr, largura_max, altura_max):
    img_rgb = cv2.cvtColor(imagem_bgr, cv2.COLOR_BGR2RGB)
    h, w = img_rgb.shape[:2]
    escala = min(largura_max / w, altura_max / h, 1.0)
    novo_w = max(int(w * escala), 1)
    novo_h = max(int(h * escala), 1)
    img_redim = cv2.resize(img_rgb, (novo_w, novo_h), interpolation=cv2.INTER_AREA)
    return ImageTk.PhotoImage(Image.fromarray(img_redim))


def listar_imagens_predefinidas(pasta="imagens"):
    nomes = ["imagem1.jpg", "imagem2.jpg", "imagem3.jpg", "imagem4.jpg"]
    return [os.path.join(pasta, n) for n in nomes]

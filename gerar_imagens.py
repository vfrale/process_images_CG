import numpy as np
import cv2
import os

os.makedirs("imagens", exist_ok=True)

# Imagem 1: Paisagem gerada com gradientes e formas coloridas
h, w = 400, 500
img1 = np.zeros((h, w, 3), dtype=np.uint8)
for y in range(h):
    img1[y, :] = [int(255 * y / h), int(100 + 100 * y / h), int(255 * (1 - y / h))]
cv2.rectangle(img1, (50, 50), (200, 200), (255, 200, 50), -1)
cv2.circle(img1, (350, 150), 80, (50, 100, 255), -1)
cv2.rectangle(img1, (100, 250), (400, 380), (80, 200, 80), -1)
cv2.circle(img1, (150, 300), 40, (200, 60, 60), -1)
cv2.circle(img1, (300, 300), 50, (255, 255, 50), -1)
cv2.imwrite("imagens/imagem1.jpg", img1)

# Imagem 2: Formas geométricas coloridas sobre fundo branco
img2 = np.ones((400, 500, 3), dtype=np.uint8) * 240
cv2.rectangle(img2, (30, 30), (200, 180), (220, 50, 50), -1)
cv2.circle(img2, (350, 100), 80, (50, 180, 220), -1)
pts = np.array([[250, 220], [400, 380], [100, 380]], np.int32)
cv2.fillPoly(img2, [pts], (80, 200, 80))
cv2.rectangle(img2, (30, 250), (200, 380), (200, 150, 50), -1)
cv2.circle(img2, (380, 320), 55, (180, 50, 200), -1)
cv2.imwrite("imagens/imagem2.jpg", img2)

# Imagem 3: Xadrez colorido (bom para testar binarização e filtros)
img3 = np.zeros((400, 500, 3), dtype=np.uint8)
tile = 50
colors = [(255, 80, 80), (80, 255, 80), (80, 80, 255), (255, 255, 80),
          (80, 255, 255), (255, 80, 255), (200, 120, 60), (60, 120, 200)]
ci = 0
for row in range(0, 400, tile):
    for col in range(0, 500, tile):
        color = colors[ci % len(colors)]
        img3[row:row+tile, col:col+tile] = color
        ci += 1
cv2.imwrite("imagens/imagem3.jpg", img3)

# Imagem 4: Foto simulada com ruido (boa para testar filtros de suavização)
np.random.seed(42)
base = np.zeros((400, 500, 3), dtype=np.uint8)
for y in range(400):
    v = int(30 + 180 * (y / 400))
    base[y, :] = [v, v // 2, 255 - v]
cv2.circle(base, (160, 160), 100, (255, 220, 100), -1)
cv2.circle(base, (340, 260), 80, (100, 200, 255), -1)
noise = np.random.randint(-40, 40, base.shape, dtype=np.int16)
img4 = np.clip(base.astype(np.int16) + noise, 0, 255).astype(np.uint8)
# Sal e pimenta
mask = np.random.random(img4.shape[:2])
img4[mask < 0.02] = 0
img4[mask > 0.98] = 255
cv2.imwrite("imagens/imagem4.jpg", img4)

print("Imagens geradas com sucesso em ./imagens/")

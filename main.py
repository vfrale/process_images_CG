import os
import subprocess
import sys

# Gera as imagens predefinidas se ainda nao existirem
if not os.path.exists(os.path.join("imagens", "imagem1.jpg")):
    subprocess.run([sys.executable, "gerar_imagens.py"], check=True)

from interface import App

if __name__ == "__main__":
    app = App()
    app.mainloop()

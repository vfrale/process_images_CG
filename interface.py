import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser

import filtros
import transformacoes
import utils

# ── Dimensões ───────────────────────────────────────────────────────────────
WIN_W, WIN_H   = 1280, 760
LARGURA_IMG    = 440
ALTURA_IMG     = 300
PAINEL_W       = 310

# ── Paleta ──────────────────────────────────────────────────────────────────
BG        = "#0d0d1a"
SURFACE   = "#13132b"
CARD      = "#1a1a35"
CARD2     = "#1f1f3d"
BORDER    = "#2c2c52"
ACCENT    = "#7c6af7"
ACCENT_H  = "#9d8fff"
ACCENT2   = "#38bdf8"
SUCCESS   = "#4ade80"
DANGER    = "#f87171"
TEXT      = "#e2e8f0"
TEXT2     = "#94a3b8"
TEXT3     = "#475569"
BTN       = "#252545"
BTN_H     = "#33336a"


# ── Estilo ttk (sliders) ────────────────────────────────────────────────────
def _aplicar_estilos(root):
    s = ttk.Style(root)
    s.theme_use("clam")
    s.configure("Accent.Horizontal.TScale",
                 background=CARD,
                 troughcolor=BORDER,
                 sliderthickness=14,
                 sliderrelief="flat")


# ════════════════════════════════════════════════════════════════════════════
#  Aplicação principal
# ════════════════════════════════════════════════════════════════════════════
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Processamento de Imagens")
        self.configure(bg=BG)
        self.minsize(900, 600)
        self.state("zoomed")

        _aplicar_estilos(self)

        self._img_original   = None
        self._img_modificada = None
        self._cor_iso        = (0, 0, 255)   # BGR
        self._foto_orig      = None
        self._foto_mod       = None
        self._idx_ativo      = 0
        self._btns_imagem    = []
        self._status_var     = tk.StringVar(value="Pronto")

        self._build()
        # adia o render inicial até o canvas ter dimensões reais
        self.after(100, lambda: self._carregar_predefinida(0))

    # ── Construção ──────────────────────────────────────────────────────────

    def _build(self):
        self._header()

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=12, pady=(8, 0))

        self._painel_imagens(body)
        self._painel_controles(body)

    def _header(self):
        bar = tk.Frame(self, bg=SURFACE, height=52)
        bar.pack(fill="x")
        bar.pack_propagate(False)

        tk.Label(bar, text="◈", bg=SURFACE, fg=ACCENT,
                 font=("Segoe UI", 18)).pack(side="left", padx=(16, 6))
        tk.Label(bar, text="Processamento de Imagens",
                 bg=SURFACE, fg=TEXT, font=("Segoe UI", 13, "bold")).pack(side="left")

        # indicador de status
        self._status_dot = tk.Label(bar, text="●", bg=SURFACE, fg=SUCCESS,
                                    font=("Segoe UI", 10))
        self._status_dot.pack(side="right", padx=(0, 8))
        tk.Label(bar, textvariable=self._status_var,
                 bg=SURFACE, fg=TEXT2, font=("Segoe UI", 9)).pack(side="right", padx=4)

        tk.Frame(self, bg=ACCENT, height=2).pack(fill="x")

    # ── Painel esquerdo: imagens ─────────────────────────────────────────────

    def _painel_imagens(self, pai):
        frame = tk.Frame(pai, bg=BG)
        frame.pack(side="left", fill="both", expand=True)

        row = tk.Frame(frame, bg=BG)
        row.pack(fill="both", expand=True)

        self._cv_orig = _ImageCard(row, "Imagem Original")
        self._cv_orig.pack(side="left", fill="both", expand=True, padx=(0, 6), pady=4)

        self._cv_mod = _ImageCard(row, "Imagem Modificada")
        self._cv_mod.pack(side="right", fill="both", expand=True, padx=(6, 0), pady=4)

        # re-renderiza sempre que o canvas for redimensionado (inclusive ao maximizar)
        self._cv_orig.canvas.bind("<Configure>", lambda e: self._render())
        self._cv_mod.canvas.bind("<Configure>", lambda e: self._render())

    # ── Painel direito: controles ────────────────────────────────────────────

    def _painel_controles(self, pai):
        outer = tk.Frame(pai, bg=BG, width=PAINEL_W)
        outer.pack(side="right", fill="y", padx=(10, 0))
        outer.pack_propagate(False)

        # scroll só ativado quando mouse está sobre o painel
        sf = _ScrollFrame(outer, bg=BG)
        sf.pack(fill="both", expand=True)
        inner = sf.inner

        self._sec_imagens(inner)
        self._sec_filtros(inner)
        self._sec_transformacoes(inner)
        self._sec_acoes(inner)

    # ── Seções ──────────────────────────────────────────────────────────────

    def _sec_imagens(self, pai):
        card = _Card(pai, "IMAGENS DISPONÍVEIS")

        row = tk.Frame(card, bg=CARD)
        row.pack(fill="x", pady=(0, 6))

        self._btns_imagem = []
        for i in range(4):
            b = _ToggleBtn(row, f"  {i+1}  ",
                           command=lambda idx=i: self._carregar_predefinida(idx))
            b.pack(side="left", padx=(0, 4))
            self._btns_imagem.append(b)

        _Btn(card, "⊕  Abrir arquivo...", self._abrir_arquivo,
             cor=ACCENT2, fg="#001a26", hover="#7dd3fc").pack(fill="x", pady=(2, 0), ipady=4)

    def _sec_filtros(self, pai):
        card = _Card(pai, "FILTROS")

        defs = [
            ("Gaussiano",  "≈", filtros.aplicar_gaussiano),
            ("Mediana",    "◎", filtros.aplicar_mediana),
            ("Laplaciano", "∇", filtros.aplicar_laplaciano),
            ("Sobel",      "⊞", filtros.aplicar_sobel),
        ]

        grid = tk.Frame(card, bg=CARD)
        grid.pack(fill="x")
        grid.columnconfigure((0, 1), weight=1)

        for i, (nome, icone, func) in enumerate(defs):
            btn = _FilterBtn(grid, icone, nome,
                             command=lambda f=func: self._aplicar_filtro(f))
            btn.grid(row=i // 2, column=i % 2, padx=3, pady=3, sticky="ew")

    def _sec_transformacoes(self, pai):
        card = _Card(pai, "TRANSFORMAÇÕES")

        self._sl_bin = _SliderRow(card, "Binarização", "⬚",
                                  command=self._aplicar_binarizacao)
        self._sl_brilho = _SliderRow(card, "Brilho", "☀",
                                     command=self._aplicar_brilho)
        self._sl_contraste = _SliderRow(card, "Contraste", "◑",
                                        command=self._aplicar_contraste)

        _linha_sep(card)

        _AcaoRow(card, "Inverter Cores", "⇄", self._aplicar_inversao)

        # isolar cor — construído manualmente para o preview ficar no frame correto
        linha_iso = tk.Frame(card, bg=CARD)
        linha_iso.pack(fill="x", pady=3)
        tk.Label(linha_iso, text="⊙", bg=CARD, fg=ACCENT,
                 font=("Segoe UI", 12), width=2).pack(side="left")
        tk.Label(linha_iso, text="Isolar Cor", bg=CARD, fg=TEXT,
                 font=("Segoe UI", 9), anchor="w").pack(side="left", fill="x", expand=True)
        _Btn(linha_iso, "Aplicar", self._aplicar_isolamento,
             cor=ACCENT, fg="white", hover=ACCENT_H,
             font=("Segoe UI", 8)).pack(side="right", padx=(2, 0), ipady=2)
        _Btn(linha_iso, "Cor", self._escolher_cor,
             cor=BTN, hover=BTN_H,
             font=("Segoe UI", 8)).pack(side="right", padx=2, ipady=2)
        self._preview_cor = tk.Label(linha_iso, bg="#ff0000", width=2,
                                     cursor="hand2", relief="flat")
        self._preview_cor.pack(side="right", padx=(0, 4))
        self._preview_cor.bind("<Button-1>", lambda e: self._escolher_cor())

        _AcaoRow(card, "Tons de Cinza", "◐", self._aplicar_cinza)

    def _sec_acoes(self, pai):
        frame = tk.Frame(pai, bg=BG)
        frame.pack(fill="x", padx=2, pady=8)
        frame.columnconfigure((0, 1), weight=1)

        _Btn(frame, "↺  Restaurar", self._restaurar,
             cor=BTN, hover=BTN_H).grid(row=0, column=0, sticky="ew", padx=(0, 4), ipady=6)
        _Btn(frame, "⬇  Salvar Imagem", self._salvar_imagem,
             cor=SUCCESS, fg="#0a1a0a", hover="#86efac").grid(row=0, column=1, sticky="ew", padx=(4, 0), ipady=6)

    # ── Lógica de imagem ────────────────────────────────────────────────────

    def _carregar_predefinida(self, idx):
        caminhos = utils.listar_imagens_predefinidas()
        try:
            img = utils.carregar_imagem(caminhos[idx])
        except Exception as e:
            messagebox.showerror("Erro", str(e))
            return
        self._img_original   = img
        self._img_modificada = img.copy()
        self._idx_ativo = idx
        for i, b in enumerate(self._btns_imagem):
            b.set_ativo(i == idx)
        self._status("Imagem carregada")
        self._render()

    def _abrir_arquivo(self):
        caminho = filedialog.askopenfilename(filetypes=utils.FORMATOS_SUPORTADOS)
        if not caminho:
            return
        try:
            img = utils.carregar_imagem(caminho)
        except Exception as e:
            messagebox.showerror("Erro", str(e))
            return
        self._img_original   = img
        self._img_modificada = img.copy()
        for b in self._btns_imagem:
            b.set_ativo(False)
        self._status("Arquivo aberto")
        self._render()

    def _render(self):
        w = self._cv_orig.canvas.winfo_width()
        h = self._cv_orig.canvas.winfo_height()
        if w <= 1: w = LARGURA_IMG
        if h <= 1: h = ALTURA_IMG

        if self._img_original is not None:
            self._foto_orig = utils.cv2_para_tk(self._img_original, w, h)
            self._cv_orig.mostrar(self._foto_orig)

        if self._img_modificada is not None:
            self._foto_mod = utils.cv2_para_tk(self._img_modificada, w, h)
            self._cv_mod.mostrar(self._foto_mod)

    def _aplicar_filtro(self, func):
        if self._img_original is None:
            return
        self._img_modificada = func(self._img_original.copy())
        self._status(f"Filtro aplicado")
        self._render()

    def _aplicar_binarizacao(self, v):
        if self._img_original is None:
            return
        self._img_modificada = transformacoes.binarizar(
            self._img_original.copy(), float(v))
        self._render()

    def _aplicar_brilho(self, v):
        if self._img_original is None:
            return
        self._img_modificada = transformacoes.ajustar_brilho(
            self._img_original.copy(), float(v))
        self._render()

    def _aplicar_contraste(self, v):
        if self._img_original is None:
            return
        self._img_modificada = transformacoes.ajustar_contraste(
            self._img_original.copy(), float(v))
        self._render()

    def _aplicar_inversao(self):
        if self._img_original is None:
            return
        self._img_modificada = transformacoes.inverter_cores(self._img_original.copy())
        self._status("Cores invertidas")
        self._render()

    def _escolher_cor(self):
        r, g, b = self._cor_iso[2], self._cor_iso[1], self._cor_iso[0]
        resultado = colorchooser.askcolor(color=(r, g, b),
                                          title="Cor para isolar")
        if resultado[0] is None:
            return
        r2, g2, b2 = int(resultado[0][0]), int(resultado[0][1]), int(resultado[0][2])
        self._cor_iso = (b2, g2, r2)
        self._preview_cor.configure(bg=resultado[1])

    def _aplicar_isolamento(self):
        if self._img_original is None:
            return
        self._img_modificada = transformacoes.isolar_cor(
            self._img_original.copy(), self._cor_iso)
        self._status("Cor isolada")
        self._render()

    def _aplicar_cinza(self):
        if self._img_original is None:
            return
        self._img_modificada = transformacoes.tons_de_cinza(self._img_original.copy())
        self._status("Tons de cinza")
        self._render()

    def _restaurar(self):
        if self._img_original is None:
            return
        self._img_modificada = self._img_original.copy()
        self._sl_bin.reset()
        self._sl_brilho.reset()
        self._sl_contraste.reset()
        self._status("Imagem restaurada")
        self._render()

    def _salvar_imagem(self):
        if self._img_modificada is None:
            messagebox.showinfo("Aviso", "Nenhuma imagem modificada.")
            return
        caminho = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=utils.FORMATOS_SUPORTADOS)
        if not caminho:
            return
        utils.salvar_imagem(self._img_modificada, caminho)
        self._status("Imagem salva")
        messagebox.showinfo("Salvo", f"Imagem salva em:\n{caminho}")

    def _status(self, msg):
        self._status_var.set(msg)


# ════════════════════════════════════════════════════════════════════════════
#  Widgets auxiliares
# ════════════════════════════════════════════════════════════════════════════

class _ImageCard(tk.Frame):
    """Painel com label e canvas para exibir uma imagem."""
    def __init__(self, pai, titulo):
        super().__init__(pai, bg=CARD, highlightthickness=1,
                         highlightbackground=BORDER)
        tk.Label(self, text=titulo, bg=CARD, fg=TEXT2,
                 font=("Segoe UI", 9, "bold")).pack(pady=(6, 0))
        self.canvas = tk.Canvas(self, bg="#08081a", highlightthickness=0,
                                width=LARGURA_IMG, height=ALTURA_IMG)
        self.canvas.pack(padx=8, pady=8, fill="both", expand=True)
        self._foto = None

    def mostrar(self, foto):
        self._foto = foto
        self.canvas.delete("all")
        w = self.canvas.winfo_width()  or LARGURA_IMG
        h = self.canvas.winfo_height() or ALTURA_IMG
        self.canvas.create_image(w // 2, h // 2, anchor="center", image=self._foto)


class _Card(tk.Frame):
    """Seção com título e borda arredondada simulada."""
    def __init__(self, pai, titulo):
        outer = tk.Frame(pai, bg=BORDER)
        outer.pack(fill="x", pady=6, padx=2)

        super().__init__(outer, bg=CARD, padx=10, pady=8)
        self.pack(fill="x", padx=1, pady=1)

        header = tk.Frame(self, bg=CARD)
        header.pack(fill="x", pady=(0, 8))
        tk.Frame(header, bg=ACCENT, width=3).pack(side="left", fill="y", padx=(0, 8))
        tk.Label(header, text=titulo, bg=CARD, fg=ACCENT,
                 font=("Segoe UI", 8, "bold")).pack(side="left")


class _ScrollFrame(tk.Frame):
    """Frame rolável — scroll só ativado quando o mouse está sobre ele."""
    def __init__(self, pai, **kw):
        super().__init__(pai, **kw)
        bg = kw.get("bg", BG)
        self._cv = tk.Canvas(self, bg=bg, highlightthickness=0)
        sb = ttk.Scrollbar(self, orient="vertical", command=self._cv.yview)
        self.inner = tk.Frame(self._cv, bg=bg)
        self._win = self._cv.create_window((0, 0), window=self.inner, anchor="nw")

        self._cv.configure(yscrollcommand=sb.set)
        self._cv.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        self.inner.bind("<Configure>", lambda e: self._cv.configure(
            scrollregion=self._cv.bbox("all")))
        self._cv.bind("<Configure>", lambda e: self._cv.itemconfig(
            self._win, width=e.width))

        # scroll só quando hover
        self._cv.bind("<Enter>", lambda e: self._cv.bind_all(
            "<MouseWheel>", self._scroll))
        self._cv.bind("<Leave>", lambda e: self._cv.unbind_all("<MouseWheel>"))

    def _scroll(self, event):
        self._cv.yview_scroll(int(-1 * (event.delta / 120)), "units")


class _SliderRow:
    """Linha com ícone, rótulo, slider e valor numérico."""
    def __init__(self, pai, rotulo, icone, command=None):
        self._cmd = command
        frame = tk.Frame(pai, bg=CARD)
        frame.pack(fill="x", pady=4)

        tk.Label(frame, text=icone, bg=CARD, fg=ACCENT,
                 font=("Segoe UI", 12), width=2).pack(side="left")
        tk.Label(frame, text=rotulo, bg=CARD, fg=TEXT,
                 font=("Segoe UI", 9), width=11, anchor="w").pack(side="left")

        self._str = tk.StringVar(value="50")
        tk.Label(frame, textvariable=self._str, bg=CARD, fg=ACCENT,
                 font=("Segoe UI", 9, "bold"), width=3,
                 anchor="e").pack(side="right")

        self._var = tk.DoubleVar(value=50)
        slider = ttk.Scale(frame, from_=0, to=100, variable=self._var,
                           orient="horizontal", style="Accent.Horizontal.TScale",
                           command=self._on_move)
        slider.pack(side="left", fill="x", expand=True, padx=6)

    def _on_move(self, v):
        self._str.set(str(int(float(v))))
        if self._cmd:
            self._cmd(v)

    def reset(self):
        self._var.set(50)
        self._str.set("50")


class _AcaoRow:
    """Linha de transformação com botão Aplicar e widget extra opcional."""
    def __init__(self, pai, rotulo, icone, command, extra_widget=None, extra_cmd=None):
        frame = tk.Frame(pai, bg=CARD)
        frame.pack(fill="x", pady=3)

        tk.Label(frame, text=icone, bg=CARD, fg=ACCENT,
                 font=("Segoe UI", 12), width=2).pack(side="left")
        tk.Label(frame, text=rotulo, bg=CARD, fg=TEXT,
                 font=("Segoe UI", 9), anchor="w").pack(side="left", fill="x", expand=True)

        if extra_widget is not None:
            extra_widget.pack(side="right", padx=(0, 4))
            if extra_cmd:
                extra_widget.bind("<Button-1>", lambda e: extra_cmd())
            _Btn(frame, "Cor", extra_cmd, cor=BTN, hover=BTN_H,
                 font=("Segoe UI", 8)).pack(side="right", padx=2, ipady=2)

        _Btn(frame, "Aplicar", command, cor=ACCENT, fg="white",
             hover=ACCENT_H, font=("Segoe UI", 8)).pack(side="right", padx=2, ipady=2)


class _ToggleBtn(tk.Button):
    """Botão que destaca quando ativo."""
    def __init__(self, pai, texto, command=None):
        super().__init__(pai, text=texto, command=command,
                         bg=BTN, fg=TEXT2, relief="flat", bd=0,
                         font=("Segoe UI", 9, "bold"),
                         padx=6, pady=5, cursor="hand2",
                         activebackground=ACCENT, activeforeground="white")
        self.bind("<Enter>", lambda e: self._hover(True))
        self.bind("<Leave>", lambda e: self._hover(False))
        self._ativo = False

    def _hover(self, on):
        if not self._ativo:
            self.config(bg=BTN_H if on else BTN, fg=TEXT if on else TEXT2)

    def set_ativo(self, ativo):
        self._ativo = ativo
        self.config(bg=ACCENT if ativo else BTN,
                    fg="white" if ativo else TEXT2)


class _FilterBtn(tk.Frame):
    """Botão de filtro com ícone grande e nome."""
    def __init__(self, pai, icone, nome, command=None):
        super().__init__(pai, bg=CARD2, cursor="hand2")
        self.config(highlightthickness=1, highlightbackground=BORDER)

        tk.Label(self, text=icone, bg=CARD2, fg=ACCENT,
                 font=("Segoe UI", 16)).pack(pady=(8, 2))
        tk.Label(self, text=nome, bg=CARD2, fg=TEXT2,
                 font=("Segoe UI", 8)).pack(pady=(0, 8))

        for w in (self, *self.winfo_children()):
            w.bind("<Button-1>", lambda e, c=command: c() if c else None)
            w.bind("<Enter>", lambda e: self._hl(True))
            w.bind("<Leave>", lambda e: self._hl(False))

    def _hl(self, on):
        cor = BTN_H if on else CARD2
        self.config(highlightbackground=ACCENT if on else BORDER)
        for w in (self, *self.winfo_children()):
            try:
                w.config(bg=cor)
            except Exception:
                pass


def _Btn(pai, texto, command=None, cor=BTN, fg=TEXT, hover=BTN_H, **kw):
    font = kw.pop("font", ("Segoe UI", 9))
    btn = tk.Button(pai, text=texto, command=command, bg=cor, fg=fg,
                    activebackground=hover, activeforeground=fg,
                    relief="flat", bd=0, font=font,
                    padx=10, pady=4, cursor="hand2", **kw)
    btn.bind("<Enter>", lambda e: btn.config(bg=hover))
    btn.bind("<Leave>", lambda e: btn.config(bg=cor))
    return btn


def _linha_sep(pai):
    tk.Frame(pai, bg=BORDER, height=1).pack(fill="x", pady=6)

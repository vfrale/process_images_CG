# Programa Interativo de Processamento de Imagens

Projeto acadêmico desenvolvido para a disciplina de Computação Gráfica — UNIJUÍ, Ciência da Computação.

**Grupo:** Guilherme Gottschefski Becker · Henrique Rafael Daltrozo · Nathan Weirich da Silva · Victor Fritsch Ribeiro

---

## Como rodar

### 1. Requisitos

- Python 3.8 ou superior
- pip disponível

### 2. Instalar dependências

```bash
python -m pip install opencv-python numpy pillow
```

### 3. Executar

```bash
python main.py
```

Na primeira execução, as 4 imagens predefinidas são geradas automaticamente na pasta `imagens/`.

---

## Estrutura do projeto

```
procimage/
├── main.py              # Entrada: gera imagens (se necessário) e inicia a app
├── interface.py         # Interface gráfica completa (tkinter)
├── filtros.py           # Implementação dos filtros de imagem
├── transformacoes.py    # Implementação das transformações
├── utils.py             # Funções auxiliares (carregar, salvar, converter)
├── gerar_imagens.py     # Geração sintética das 4 imagens predefinidas
└── imagens/
    ├── imagem1.jpg      # Gradiente com formas coloridas
    ├── imagem2.jpg      # Formas geométricas sobre fundo claro
    ├── imagem3.jpg      # Padrão xadrez colorido
    └── imagem4.jpg      # Imagem com ruído (sal e pimenta)
```

---

## Funcionalidades

### Filtros

| Filtro | Efeito |
|---|---|
| **Gaussiano** | Suaviza a imagem com média ponderada pela distribuição gaussiana, reduzindo ruídos |
| **Mediana** | Remove ruídos pontuais (sal e pimenta) substituindo cada pixel pela mediana da vizinhança |
| **Laplaciano** | Realça bordas detectando variações bruscas de intensidade (segunda derivada) |
| **Sobel** | Detecta bordas orientadas calculando gradientes horizontal e vertical |

### Transformações

| Transformação | Controle | Comportamento |
|---|---|---|
| **Binarização** | Slider 0–100 | Define o limiar: pixels acima viram branco, abaixo viram preto |
| **Brilho** | Slider 0–100 | 50 = neutro; abaixo de 50 escurece, acima de 50 clareia |
| **Contraste** | Slider 0–100 | 50 = neutro; abaixo achata tons, acima acentua diferenças |
| **Inverter Cores** | Botão | Aplica o negativo digital (complemento de cada canal) |
| **Isolar Cor** | Seletor de cor + Botão | Mantém a cor escolhida; converte o restante para cinza (via HSV) |
| **Tons de Cinza** | Botão | Combina canais RGB em uma única intensidade |

### Outras funcionalidades

- **Vista lado a lado** — imagem original e modificada exibidas simultaneamente
- **Restaurar** — desfaz todas as alterações e reseta os sliders
- **Salvar Imagem** — exporta a imagem modificada em PNG, JPG ou BMP
- **Abrir arquivo** — carrega qualquer imagem do computador (PNG, JPG, BMP)

---

## Detalhes de implementação

- Todos os filtros e transformações operam **sobre a imagem original**, nunca acumulando efeitos.
- O isolamento de cor usa o **espaço de cores HSV** para tolerância de matiz, o que torna a seleção robusta a variações de brilho e saturação.
- Os sliders de brilho e contraste têm **50 como ponto neutro**: o mapeamento é linear em torno desse valor.
- A interface usa **tkinter** com tema escuro customizado e suporte a scroll com o mouse na coluna de controles.

---

## Divisão de responsabilidades

| Integrante | Responsabilidade |
|---|---|
| Victor | Interface gráfica |
| Henrique | Implementação dos filtros |
| Guilherme | Implementação das transformações |
| Nathan | Testes, integração e documentação |

---

## Referências

- GONZALEZ, R. C.; WOODS, R. E. *Processamento Digital de Imagens*. 3. ed. Pearson, 2010.
- AZEVEDO, E.; CONCI, A.; LETA, F. *Computação Gráfica: Teoria e Prática*. Alta Books, 2022.
- OpenCV — https://opencv.org
- NumPy — https://numpy.org

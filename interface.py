#Imports de bibliotecas utilizados do Python
import random
import re
from pathlib import Path
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

#import de módulos utilizados
import digimon_dao
import logicawordle

#localiza o caminho até as imagens
PASTA_IMAGENS = Path(__file__).resolve().parent / "imgs"

#realiza a conversão do nome do digimon para a
#formatação do nome dos arquivos de imagens
#removendo caracteres especiais e espaços
def nome_jpg(nome_digimon: str) -> Path:
    limpo = re.sub(r'[<>:"/\\|?*]', "", nome_digimon)
    limpo = re.sub(r"\s+", " ", limpo).strip()
    return PASTA_IMAGENS / f"{limpo}.jpg"


class Janela(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Digimon Wordle")

        try:
            self.state("zoomed")
        except Exception:
            self.geometry("1100x800")

        # Inicialização do banco e sorteio do Alvo
        self.dao = digimon_dao.DigimonDAO()
        target_id = random.randint(1, 476)
        self.digimon_alvo = self.dao.buscar_por_id(target_id)

        # Variáveis de controle da partida
        self.MAX_LINHAS = 10
        self.COLS_TEXTO = 4
        self.tentativa_atual = 0
        self.jogo_encerrado = False

        # Matrizes de estado para o histórico
        self.matriz_vars = [[tk.StringVar(value="") for _ in range(self.COLS_TEXTO)] for _ in range(self.MAX_LINHAS)]
        self.matriz_imagens = [None for _ in range(self.MAX_LINHAS)]
        self.labels_imagens = []
        self.labels_texto = []
        self.cache_imagens: dict[tuple[str, tuple[int, int]], ImageTk.PhotoImage] = {}

        # Imagem principal do Digimon (90x90 pixels para economizar espaço vertical)
        img_principal = Image.new("RGB", (90, 90), color="#e9ecef")
        self.foto_principal = ImageTk.PhotoImage(img_principal)

        # Miniaturas do histórico ajustadas para 50x50 pixels (cabem as 10 linhas confortavelmente)
        img_vazia = Image.new("RGB", (50, 50), color="#e9ecef")

        self.foto_vazia = ImageTk.PhotoImage(img_vazia)

        # Dicionário de cores
        self.mapa_cores = {
            "Verde": "#28a745",
            "Amarelo": "#ffc107",
            "Vermelho": "#dc3545"
        }

        self.criarwidgets()
    
    #encontra e carrega a imagem do digimon designada (chute ou alvo)
    def carregar_imagem_digimon(self, nome_digimon: str, tamanho: tuple[int, int]) -> ImageTk.PhotoImage:
        chave = (nome_digimon, tamanho)
        if chave in self.cache_imagens:
            return self.cache_imagens[chave]

        caminho = nome_jpg(nome_digimon)
        if caminho.exists():
            img = Image.open(caminho).convert("RGB")
            img = img.resize(tamanho, Image.Resampling.LANCZOS)
            foto = ImageTk.PhotoImage(img)
        else:
            cor = "#e9ecef" if tamanho == (90, 90) else "#dc3545"
            foto = ImageTk.PhotoImage(Image.new("RGB", tamanho, color=cor))

        self.cache_imagens[chave] = foto
        return foto

    #montagem dos widgests da tela
    def criarwidgets(self):
        frame_central = tk.Frame(self)
        frame_central.pack(expand=True, anchor="center")

        #Digimon Alvo
        self.lbl_digimon_principal = tk.Label(frame_central, image=self.foto_principal, relief="solid", borderwidth=1)
        self.lbl_digimon_principal.pack(pady=4)
        #Label para mensagem do resultado final
        self.lbl_resultado = tk.Label(frame_central, text=f"Tentativas: 0/{self.MAX_LINHAS}", font=("Arial", 11, "bold"))
        self.lbl_resultado.pack(pady=4)
        #Entrada para o chute
        self.entry_chute = tk.Entry(frame_central, font=("Arial", 11), width=25, justify="center")
        self.entry_chute.pack(pady=4)
        self.entry_chute.bind("<Return>", lambda event: self.conferir())

        # Container horizontal para colocar "Chutar" e "Reiniciar" lado a lado
        frame_botoes = tk.Frame(frame_central)
        frame_botoes.pack(pady=6)
        #Botão Chutar
        self.btn_chutar = tk.Button(
            frame_botoes,
            text="Chutar",
            command=self.conferir,
            font=("Arial", 10, "bold"),
            width=14,
            bg="darkblue",
            fg="white"
        )
        self.btn_chutar.pack(side="left", padx=5)
        #Botão reiniciar
        self.btn_reiniciar = tk.Button(
            frame_botoes,
            text="Reiniciar",
            command=self.reiniciar_jogo,
            font=("Arial", 10, "bold"),
            width=14,
            bg="#6c757d",
            fg="white"
        )
        self.btn_reiniciar.pack(side="left", padx=5)

        #Grade de Histórico (10 tentativas)
        container_grid = tk.Frame(frame_central)
        container_grid.pack(pady=4)

        for r in range(self.MAX_LINHAS):
            # Coluna 0: Imagem da tentativa (50x50)
            lbl_img = tk.Label(container_grid, image=self.foto_vazia, bg="#e9ecef", relief="solid", borderwidth=1)
            lbl_img.grid(row=r, column=0, padx=3, pady=1, sticky="nsew")
            self.labels_imagens.append(lbl_img)

            linha_labels = []
            # Colunas 1 a 4: Atributo, Nível, Tipo e Cor
            for c in range(self.COLS_TEXTO):
                lbl = tk.Label(
                    container_grid,
                    textvariable=self.matriz_vars[r][c],
                    width=16,
                    height=2,          # Mantém espaço confortável caso quebre em 2 linhas
                    wraplength=120,    # Quebra o texto automaticamente ao chegar em 120px
                    relief="solid",
                    borderwidth=1,
                    anchor="center",
                    justify="center",  # Centraliza o texto quando houver mais de uma linha
                    padx=5,
                    pady=2
                )
                lbl.grid(row=r, column=c+1, padx=3, pady=2, sticky="nsew")
                linha_labels.append(lbl)

            self.labels_texto.append(linha_labels)

    #Função de conferência do botão chutar
    def conferir(self):
        if self.jogo_encerrado:
            return

        # 1. Lê e limpa o texto digitado
        texto_digitado = self.entry_chute.get().lower().replace(" ", "")
        if not texto_digitado:
            return

        # 2. Busca o Digimon no banco
        digimon_chute = self.dao.buscar_por_nome(texto_digitado)
        if digimon_chute is None:
            messagebox.showwarning("Aviso", "Digimon não encontrado! Verifique a digitação.")
            return

        # 3. Chama o módulo de lógica
        resultado = logicawordle.verificar_chute(self.digimon_alvo, digimon_chute)
        cores_retorno = resultado[:4]
        acertou = resultado[-1]

        # 4. Desempacota dados do Alvo e do Chute
        _, nome_alvo, _, nivel_alvo, _, _ = self.digimon_alvo
        _, c_nome, c_atributo, c_nivel, c_tipo, c_cor = digimon_chute

        # Gera a seta de nível (' ↑', ' ↓' ou '')
        seta = logicawordle.comparar_nivel(nivel_alvo, c_nivel)
        texto_nivel_com_seta = f"{c_nivel}{seta}"

        atributos_texto = [c_atributo, texto_nivel_com_seta, c_tipo, c_cor]

        # 5. Atualiza a grade na tela
        linha = self.tentativa_atual

        img_linha = self.carregar_imagem_digimon(c_nome, (50, 50))
        self.labels_imagens[linha].config(image=img_linha)
        self.matriz_imagens[linha] = img_linha

        for col in range(self.COLS_TEXTO):
            self.matriz_vars[linha][col].set(atributos_texto[col])
            cor_hex = self.mapa_cores.get(cores_retorno[col], "#e9ecef")
            cor_texto = "black" if cores_retorno[col] == "Amarelo" else "white"
            self.labels_texto[linha][col].config(bg=cor_hex, fg=cor_texto)

        # 6. Atualiza contadores e limpa entrada
        self.tentativa_atual += 1
        self.entry_chute.delete(0, tk.END)

        # 7. Verifica fim de jogo
        if acertou:
            self.jogo_encerrado = True
            foto_alvo = self.carregar_imagem_digimon(nome_alvo, (90, 90))
            self.lbl_digimon_principal.config(image=foto_alvo)
            self.lbl_resultado.config(text=f"Você acertou ({nome_alvo.capitalize()}) em {self.tentativa_atual} tentativa(s)!", fg="#28a745")
            self.btn_chutar.config(state="disabled")
            self.entry_chute.config(state="disabled")

        elif self.tentativa_atual >= self.MAX_LINHAS:
            self.jogo_encerrado = True
            foto_alvo = self.carregar_imagem_digimon(nome_alvo, (90, 90))
            self.lbl_digimon_principal.config(image=foto_alvo)
            self.lbl_resultado.config(text=f"O Digimon correto era: {nome_alvo.capitalize()}", fg="#dc3545")
            self.btn_chutar.config(state="disabled")
            self.entry_chute.config(state="disabled")

        else:
            self.lbl_resultado.config(text=f"Tentativas: {self.tentativa_atual}/{self.MAX_LINHAS}")

    #Limpa todos os campos e sorteia novo digimon alvo
    def reiniciar_jogo(self):
        target_id = random.randint(1, 476)
        self.digimon_alvo = self.dao.buscar_por_id(target_id)
        self.tentativa_atual = 0
        self.jogo_encerrado = False

        self.lbl_digimon_principal.config(image=self.foto_principal)
        self.lbl_resultado.config(text=f"Tentativas: 0/{self.MAX_LINHAS}", fg="black")

        self.entry_chute.config(state="normal")
        self.entry_chute.delete(0, tk.END)
        self.btn_chutar.config(state="normal")

        cor_padrao = self.cget("bg")

        for r in range(self.MAX_LINHAS):
            self.labels_imagens[r].config(image=self.foto_vazia, bg="#e9ecef")
            self.matriz_imagens[r] = None

            for c in range(self.COLS_TEXTO):
                self.matriz_vars[r][c].set("")
                self.labels_texto[r][c].config(bg=cor_padrao, fg="black")


if __name__ == "__main__":
    janela = Janela()
    janela.mainloop()
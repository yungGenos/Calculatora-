import tkinter as tk
from tkinter import font as tkfont
import math

class Calculadora:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora")
        self.root.geometry("360x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")

        self.expressao = ""
        self.novo_numero = True

        self._construir_ui()

    def _construir_ui(self):
        # Display
        frame_display = tk.Frame(self.root, bg="#1a1a2e", pady=20)
        frame_display.pack(fill="x", padx=20)

        self.label_expr = tk.Label(
            frame_display,
            text="",
            font=("Courier New", 14),
            bg="#1a1a2e",
            fg="#555580",
            anchor="e",
            width=18
        )
        self.label_expr.pack(fill="x")

        self.label_resultado = tk.Label(
            frame_display,
            text="0",
            font=("Courier New", 42, "bold"),
            bg="#1a1a2e",
            fg="#e0e0ff",
            anchor="e",
            width=10
        )
        self.label_resultado.pack(fill="x")

        # Separador
        sep = tk.Frame(self.root, bg="#2a2a4e", height=2)
        sep.pack(fill="x", padx=20, pady=5)

        # Frame dos botões
        frame_botoes = tk.Frame(self.root, bg="#1a1a2e", padx=15, pady=10)
        frame_botoes.pack(fill="both", expand=True)

        # Layout dos botões: (texto, linha, coluna, colspan, tipo)
        botoes = [
            ("C",   0, 0, 1, "func"),
            ("±",   0, 1, 1, "func"),
            ("%",   0, 2, 1, "func"),
            ("÷",   0, 3, 1, "op"),

            ("7",   1, 0, 1, "num"),
            ("8",   1, 1, 1, "num"),
            ("9",   1, 2, 1, "num"),
            ("×",   1, 3, 1, "op"),

            ("4",   2, 0, 1, "num"),
            ("5",   2, 1, 1, "num"),
            ("6",   2, 2, 1, "num"),
            ("−",   2, 3, 1, "op"),

            ("1",   3, 0, 1, "num"),
            ("2",   3, 1, 1, "num"),
            ("3",   3, 2, 1, "num"),
            ("+",   3, 3, 1, "op"),

            ("0",   4, 0, 2, "num"),
            (",",   4, 2, 1, "num"),
            ("=",   4, 3, 1, "igual"),
        ]

        cores = {
            "num":   {"bg": "#16213e", "fg": "#e0e0ff", "hover": "#1f2b52"},
            "func":  {"bg": "#2a2a4e", "fg": "#a0a0cc", "hover": "#3a3a6e"},
            "op":    {"bg": "#7b2d8b", "fg": "#ffffff", "hover": "#9b3dab"},
            "igual": {"bg": "#00b4d8", "fg": "#ffffff", "hover": "#0096c7"},
        }

        for texto, linha, col, colspan, tipo in botoes:
            c = cores[tipo]
            btn = tk.Button(
                frame_botoes,
                text=texto,
                font=("Courier New", 20, "bold"),
                bg=c["bg"],
                fg=c["fg"],
                activebackground=c["hover"],
                activeforeground=c["fg"],
                relief="flat",
                bd=0,
                cursor="hand2",
                command=lambda t=texto: self._clique(t)
            )
            btn.grid(
                row=linha, column=col,
                columnspan=colspan,
                padx=5, pady=5,
                sticky="nsew",
                ipady=14
            )

            # Hover effect
            btn.bind("<Enter>", lambda e, b=btn, h=c["hover"]: b.config(bg=h))
            btn.bind("<Leave>", lambda e, b=btn, bg=c["bg"]: b.config(bg=bg))

        for i in range(5):
            frame_botoes.rowconfigure(i, weight=1)
        for j in range(4):
            frame_botoes.columnconfigure(j, weight=1)

        # Atalhos de teclado
        self.root.bind("<Key>", self._teclado)

    def _atualizar_display(self, valor, expr=""):
        texto = str(valor)
        if len(texto) > 12:
            texto = f"{float(texto):.6e}"
        self.label_resultado.config(text=texto)
        self.label_expr.config(text=expr)

    def _clique(self, tecla):
        if tecla == "C":
            self.expressao = ""
            self._atualizar_display("0")

        elif tecla == "=":
            try:
                expr = self.expressao.replace("÷", "/").replace("×", "*").replace("−", "-").replace(",", ".")
                resultado = eval(expr)
                if isinstance(resultado, float) and resultado.is_integer():
                    resultado = int(resultado)
                self._atualizar_display(resultado, self.expressao + " =")
                self.expressao = str(resultado).replace(".", ",")
            except:
                self._atualizar_display("Erro")
                self.expressao = ""

        elif tecla == "±":
            try:
                if self.expressao and self.expressao not in ("", "0"):
                    if self.expressao.startswith("−"):
                        self.expressao = self.expressao[1:]
                    else:
                        self.expressao = "−" + self.expressao
                    self._atualizar_display(self.expressao)
            except:
                pass

        elif tecla == "%":
            try:
                resultado = float(self.expressao.replace(",", ".")) / 100
                if resultado == int(resultado):
                    resultado = int(resultado)
                self.expressao = str(resultado).replace(".", ",")
                self._atualizar_display(self.expressao)
            except:
                pass

        else:
            self.expressao += tecla
            self._atualizar_display(self.expressao)

    def _teclado(self, evento):
        mapa = {
            "Return": "=", "KP_Enter": "=",
            "BackSpace": "C", "Escape": "C",
            "/": "÷", "*": "×", "-": "−", "+": "+",
            ".": ",", ",": ",",
        }
        tecla = evento.char
        keysym = evento.keysym

        if keysym in mapa:
            self._clique(mapa[keysym])
        elif tecla in "0123456789":
            self._clique(tecla)


def main():
    root = tk.Tk()
    app = Calculadora(root)
    root.mainloop()


if __name__ == "__main__":
    main()

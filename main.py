from tkinter import Tk, Button
from letras import run_letras
from numeros import run_numeros
from frases import run_frases


def main():
    root = Tk()
    root.title("Sistema de Traducción de Lenguaje de Señas")

    btn_letras = Button(root, text="Letras", width=20, height=2,
                        command=run_letras)
    btn_letras.pack(pady=10)

    btn_numeros = Button(root, text="Números", width=20, height=2,
                         command=run_numeros)
    btn_numeros.pack(pady=10)

    btn_frases = Button(root, text="Frases", width=20, height=2,
                        command=run_frases)
    btn_frases.pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()

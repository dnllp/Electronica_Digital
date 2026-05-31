import tkinter as tk
import random

class SimuladorArquitectura:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Datos: Bit, Nibble, Byte y Word")
        self.root.geometry("820x520")
        self.root.configure(bg="#121212")

        # Generar 16 bits aleatorios iniciales (un Word de 16 bits)
        self.bits = [random.randint(0, 1) for _ in range(16)]
        
        # Fases de la animación para ir explicando cada concepto
        self.fases = ["WORD", "BYTE", "NIBBLE", "BIT", "MSB_LSB"]
        self.fase_actual = 0

        # Canvas principal
        self.canvas = tk.Canvas(root, width=500, height=480, bg="#121212", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=20)

        # Panel explicativo dinámico
        self.panel = tk.Frame(root, bg="#121212")
        self.panel.pack(side=tk.RIGHT, fill=tk.Y, padx=20, pady=30)

        self.lbl_concepto = tk.Label(self.panel, text="", font=("Arial", 18, "bold"), fg="#ffb86c", bg="#121212")
        self.lbl_concepto.pack(anchor="w", pady=5)

        self.lbl_desc = tk.Label(self.panel, text="", font=("Arial", 11), fg="#ffffff", bg="#121212", justify="left", wraplength=260)
        self.lbl_desc.pack(anchor="w", pady=10)

        # Botones
        self.btn_next = tk.Button(self.panel, text="Siguiente Concepto", command=self.siguiente_fase, bg="#50fa7b", fg="black", font=("Arial", 10, "bold"), padx=10, pady=5)
        self.btn_next.pack(anchor="w", pady=10)

        self.btn_rand = tk.Button(self.panel, text="Cambiar Datos (Random)", command=self.aleatorizar, bg="#282a36", fg="white", font=("Arial", 10))
        self.btn_rand.pack(anchor="w", pady=5)

        self.actualizar_pantalla()

    def siguiente_fase(self):
        self.fase_actual = (self.fase_actual + 1) % len(self.fases)
        self.actualizar_pantalla()

    def aleatorizar(self):
        self.bits = [random.randint(0, 1) for _ in range(16)]
        self.actualizar_pantalla()

    def actualizar_pantalla(self):
        self.canvas.delete("all")
        fase = self.fases[self.fase_actual]

        # Configuración de dibujo de las celdas de bits
        box_w, box_h = 24, 35
        start_x = 50
        y_pos = 180

        # --- DIBUJAR LOS 16 BITS (WORD) ---
        for i in range(16):
            x1 = start_x + (i * box_w)
            y1 = y_pos
            x2 = x1 + box_w
            y2 = y1 + box_h

            # Determinar color de fondo según la fase explicativa
            fill_color = "#282a36"  # Color base oscuro
            outline_color = "#44475a"
            text_color = "#ffffff"

            if fase == "WORD":
                fill_color = "#bd93f9" # Violeta para todo el Word
                text_color = "black"
            elif fase == "BYTE":
                fill_color = "#ff5555" if i < 8 else "#ffb86c" # Dividido en 2 Bytes
                text_color = "black"
            elif fase == "NIBBLE":
                colores_nibble = ["#50fa7b", "#8be9fd", "#ff79c6", "#f1fa8c"]
                fill_color = colores_nibble[i // 4] # 4 colores para 4 Nibbles
                text_color = "black"
            elif fase == "BIT" and i == 11: # Resaltar un solo bit como ejemplo
                fill_color = "#ff5555"
                text_color = "white"
                outline_color = "white"
            elif fase == "MSB_LSB":
                if i == 0: fill_color = "#ff5555"     # MSB (Izquierda)
                elif i == 15: fill_color = "#50fa7b"  # LSB (Derecha)
                if i == 0 or i == 15: text_color = "black"

            # Dibujar casilla del bit
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill_color, outline=outline_color, width=2)
            # Dibujar el valor (0 ó 1)
            self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text=str(self.bits[i]), fill=text_color, font=("Consolas", 14, "bold"))
            # Dibujar el índice de posición (15 abajo hasta 0)
            self.canvas.create_text((x1+x2)/2, y1 - 15, text=str(15 - i), fill="#666", font=("Arial", 9))

        # --- ACTUALIZAR TEXTOS Y LLAMADOS VISUALES DEPENDIENDO DE LA FASE ---
        if fase == "WORD":
            self.lbl_concepto.config(text="WORD (Palabra)", fg="#bd93f9")
            self.lbl_desc.config(text="Es la agrupación de bits nativa de la arquitectura del procesador. En este ejemplo vemos una Word de 16 bits.\n\nHoy en día los procesadores modernos operan con Words de 32 o 64 bits de golpe.")
            self.canvas.create_rectangle(start_x-5, y_pos-25, start_x+(16*box_w)+5, y_pos+box_h+10, outline="#bd93f9", width=2)
            self.canvas.create_text(240, y_pos+60, text="← 1 Word Completa (16 bits) →", fill="#bd93f9", font=("Arial", 12, "bold"))

        elif fase == "BYTE":
            self.lbl_concepto.config(text="BYTE (8 bits)", fg="#ffb86c")
            self.lbl_desc.config(text="Un Byte es un conjunto estricto de 8 bits. Con 8 bits se pueden lograr 256 combinaciones posibles (del 0 al 255).\n\n¡Nuestra palabra de 16 bits está formada por exactamente 2 Bytes!")
            # Corchetes para los 2 bytes
            self.canvas.create_text(145, y_pos+60, text="← Byte Alto (8 bits) →", fill="#ff5555", font=("Arial", 10, "bold"))
            self.canvas.create_text(335, y_pos+60, text="← Byte Bajo (8 bits) →", fill="#ffb86c", font=("Arial", 10, "bold"))

        elif fase == "NIBBLE":
            self.lbl_concepto.config(text="NIBBLE (4 bits)", fg="#50fa7b")
            self.lbl_desc.config(text="Un Nibble es la mitad de un Byte (4 bits). Es sumamente útil en electrónica digital porque 4 bits representan exactamente un dígito Hexadecimal (0 al F) o un dígito BCD.")
            for n in range(4):
                self.canvas.create_text(start_x+ (n*4*box_w) + 45, y_pos+60, text=f"Nibble {3-n}", fill="white", font=("Arial", 9, "bold"))

        elif fase == "BIT":
            self.lbl_concepto.config(text="BIT", fg="#ff5555")
            self.lbl_desc.config(text="La unidad mínima de información en computación electrónica (Binary Digit). Solo puede tomar dos estados físicos: 0 (apagado/0V) o 1 (encendido/5V o 3.3V).")
            x_bit = start_x + (11 * box_w) + 12
            self.canvas.create_line(x_bit, y_pos+50, x_bit, y_pos+a_marcar_y(box_h), fill="#ff5555", arrow=tk.LAST, width=2)
            self.canvas.create_text(x_bit, y_pos+65, text="Un solo Bit", fill="#ff5555", font=("Arial", 11, "bold"))

        elif fase == "MSB_LSB":
            self.lbl_concepto.config(text="MSB y LSB", fg="#8be9fd")
            self.lbl_desc.config(text="• MSB (Most Significant Bit): Es el bit de la extrema izquierda. Tiene el mayor peso matemático (en este caso vale 2^15).\n\n• LSB (Least Significant Bit): Es el bit de la extrema derecha (posición 0). Es el que determina si el número es par o impar.")
            # Señalar MSB
            self.canvas.create_text(start_x+12, y_pos-40, text="MSB\n(Bit Más\nSignificativo)", fill="#ff5555", font=("Arial", 9, "bold"), justify="center")
            self.canvas.create_line(start_x+12, y_pos-18, start_x+12, y_pos-2, fill="#ff5555", arrow=tk.LAST)
            # Señalar LSB
            self.canvas.create_text(start_x+(15*box_w)+12, y_pos-40, text="LSB\n(Bit Menos\nSignificativo)", fill="#50fa7b", font=("Arial", 9, "bold"), justify="center")
            self.canvas.create_line(start_x+(15*box_w)+12, y_pos-18, start_x+(15*box_w)+12, y_pos-2, fill="#50fa7b", arrow=tk.LAST)

def a_marcar_y(h): return h + 5

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorArquitectura(root)
    root.mainloop()
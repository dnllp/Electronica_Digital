import tkinter as tk

class SimuladorExceso3:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Código Exceso-3 (XS-3)")
        self.root.geometry("780x480")
        self.root.configure(bg="#121212")

        self.contador = 0
        self.running = True

        # Canvas para gráficos (Circuitos y LEDs)
        self.canvas = tk.Canvas(root, width=450, height=420, bg="#121212", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=20, pady=20)

        # Panel lateral de información de Electrónica Digital
        self.panel = tk.Frame(root, bg="#121212")
        self.panel.pack(side=tk.RIGHT, fill=tk.Y, padx=20, pady=40)

        self.lbl_title = tk.Label(self.panel, text="CÓDIGO EXCESO-3", font=("Arial", 18, "bold"), fg="#ffb86c", bg="#121212")
        self.lbl_title.pack(anchor="w", pady=5)

        self.lbl_decimal = tk.Label(self.panel, text="Dígito Decimal: 0", font=("Arial", 14), fg="#ffffff", bg="#121212")
        self.lbl_decimal.pack(anchor="w", pady=5)

        self.lbl_bcd = tk.Label(self.panel, text="Equivalente BCD: 0000", font=("Consolas", 12), fg="#8be9fd", bg="#121212")
        self.lbl_bcd.pack(anchor="w", pady=2)

        self.lbl_xs3 = tk.Label(self.panel, text="Salida XS-3:     0011", font=("Consolas", 14, "bold"), fg="#50fa7b", bg="#121212")
        self.lbl_xs3.pack(anchor="w", pady=10)

        # Nota teórica explicativa para tu materia
        nota = ("\nPROPIEDAD CLAVE:\n"
                "• Es un código AUTOCOMPLEMENTARIO.\n"
                "  Si inviertes los bits del '0' (0011),\n"
                "  obtienes el '9' (1100).\n"
                "• Rango válido en binario puro:\n"
                "  Desde 0011 (3) hasta 1100 (12).\n"
                "• Las combinaciones 0000, 0001, 0010\n"
                "  y de 1101 a 1111 son prohibidas.")
        tk.Label(self.panel, text=nota, font=("Arial", 10, "italic"), fg="#ff79c6", bg="#121212", justify="left").pack(anchor="w", pady=15)

        self.btn_pause = tk.Button(self.panel, text="Pausar / Continuar", command=self.toggle, bg="#333", fg="white", font=("Arial", 10, "bold"))
        self.btn_pause.pack(anchor="w", pady=5)

        self.actualizar()

    def toggle(self):
        self.running = not self.running
        if self.running:
            self.actualizar()

    def actualizar(self):
        if not self.running:
            return

        # Calcular valores
        bcd_str = f"{self.contador:04b}"
        exceso_3_val = self.contador + 3
        xs3_str = f"{exceso_3_val:04b}"

        # Actualizar textos del panel
        self.lbl_decimal.config(text=f"Dígito Decimal: {self.contador}")
        self.lbl_bcd.config(text=f"Equivalente BCD: {bcd_str}")
        self.lbl_xs3.config(text=f"Salida XS-3:     {xs3_str}")

        self.canvas.delete("all")

        # --- DIBUJAR BLOQUES DEL CIRCUITO ---
        # Bloque de Entrada (Contador/BCD)
        self.canvas.create_rectangle(30, 80, 150, 180, fill="#282a36", outline="#6272a4", width=2)
        self.canvas.create_text(90, 120, text=f"Dígito: {self.contador}\n(BCD: {bcd_str})", fill="white", font=("Arial", 11, "bold"), justify="center")

        # Flechas de datos intermedios
        self.canvas.create_line(150, 130, 220, 130, fill="#8be9fd", width=3, arrow=tk.LAST)
        self.canvas.create_text(185, 115, text="+3", fill="#8be9fd", font=("Arial", 10, "bold"))

        # Bloque Convertidor / Sumador aritmético
        self.canvas.create_rectangle(220, 80, 360, 180, fill="#ffb86c", outline="#ff9f43", width=2)
        self.canvas.create_text(290, 130, text="SUMADOR\n(Circuito Combinacional)", fill="black", font=("Arial", 10, "bold"), justify="center")

        # Flecha hacia las líneas de salida
        self.canvas.create_line(290, 180, 290, 250, fill="#50fa7b", width=3, arrow=tk.LAST)

        # --- DIBUJAR LOS LEDS DE SALIDA EXCESO-3 ---
        self.canvas.create_text(30, 260, text="Líneas de Salida Exceso-3 (X3, X2, X1, X0):", fill="white", font=("Arial", 11, "bold"), anchor="w")
        
        pos_x_leds = [70, 160, 250, 340]
        letras_bits = ['X3 (MSB)', 'X2', 'X1', 'X0 (LSB)']

        for i, bit in enumerate(xs3_str):
            x = pos_x_leds[i]
            color_led = "#50fa7b" if bit == "1" else "#222"
            outline_led = "#fff" if bit == "1" else "#444"

            # Dibujar cables de conexión desde el sumador hasta los LEDs
            self.canvas.create_line(290, 220, x, 220, fill="#50fa7b", width=2)
            self.canvas.create_line(x, 220, x, 290, fill="#50fa7b", width=2)

            # Dibujar el LED físico
            self.canvas.create_oval(x-20, 290, x+20, 330, fill=color_led, outline=outline_led, width=2)
            
            # Etiquetas informativas
            self.canvas.create_text(x, 275, text=letras_bits[i], fill="#aaa", font=("Arial", 9, "bold"))
            self.canvas.create_text(x, 310, text=bit, fill="black" if bit == "1" else "#666", font=("Arial", 11, "bold"))

        # Ecuación matemática visual en la parte inferior
        eq_texto = f"Fórmula: {self.contador} + 3 = {exceso_3_val}  -->  En binario: {xs3_str}"
        self.canvas.create_text(225, 390, text=eq_texto, fill="#ff79c6", font=("Consolas", 11, "bold"))

        # Avanzar el contador decimal (0 al 9)
        self.contador = (self.contador + 1) % 10

        # Velocidad de actualización: 1.5 segundos para poder analizar el cambio matemático
        self.root.after(1500, self.actualizar)

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorExceso3(root)
    root.mainloop()
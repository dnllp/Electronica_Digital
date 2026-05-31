import tkinter as tk

class SimuladorBCD:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Código BCD y Display 7 Segmentos")
        self.root.geometry("750x450")
        self.root.configure(bg="#121212")

        self.contador = 0
        self.running = True

        # Tabla de verdad BCD a 7 Segmentos (A, B, C, D, E, F, G)
        # 1 significa encendido, 0 apagado
        self.tabla_7seg = {
            0: (1, 1, 1, 1, 1, 1, 0),
            1: (0, 1, 1, 0, 0, 0, 0),
            2: (1, 1, 0, 1, 1, 0, 1),
            3: (1, 1, 1, 1, 0, 0, 1),
            4: (0, 1, 1, 0, 0, 1, 1),
            5: (1, 0, 1, 1, 0, 1, 1),
            6: (1, 0, 1, 1, 1, 1, 1),
            7: (1, 1, 1, 0, 0, 0, 0),
            8: (1, 1, 1, 1, 1, 1, 1),
            9: (1, 1, 1, 1, 0, 1, 1)
        }

        # --- INTERFAZ GRÁFICA ---
        # Canvas para el Display y los LEDs
        self.canvas = tk.Canvas(root, width=400, height=400, bg="#121212", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=20)

        # Panel lateral de información
        self.panel = tk.Frame(root, bg="#121212")
        self.panel.pack(side=tk.RIGHT, fill=tk.Y, padx=20, pady=40)

        self.lbl_decimal = tk.Label(self.panel, text="Dígito Decimal: 0", font=("Arial", 18, "bold"), fg="#ffffff", bg="#121212")
        self.lbl_decimal.pack(anchor="w", pady=10)

        self.lbl_bcd = tk.Label(self.panel, text="Código BCD (DCBA): 0000", font=("Consolas", 16, "bold"), fg="#50fa7b", bg="#121212")
        self.lbl_bcd.pack(anchor="w", pady=5)

        # Nota teórica explicativa
        nota = ("\nTEORÍA DE ELECTRÓNICA DIGITAL:\n"
                "• El BCD solo utiliza 4 bits para\n"
                "  representar del 0 al 9.\n"
                "• Las combinaciones del 10 al 15\n"
                "  (1010 a 1111) son INVÁLIDAS.\n"
                "• El circuito integrado típico para\n"
                "  esto es el decodificador 74LS47.")
        tk.Label(self.panel, text=nota, font=("Arial", 10, "italic"), fg="#8be9fd", bg="#121212", justify="left").pack(anchor="w", pady=15)

        self.btn_pause = tk.Button(self.panel, text="Pausar / Continuar", command=self.toggle, bg="#333", fg="white", font=("Arial", 10, "bold"))
        self.btn_pause.pack(anchor="w", pady=10)

        # Coordenadas de los segmentos del display (A, B, C, D, E, F, G)
        self.seg_coords = {
            'A': (120, 60, 200, 70),
            'B': (200, 70, 210, 150),
            'C': (200, 170, 210, 250),
            'D': (120, 250, 200, 260),
            'E': (110, 170, 120, 250),
            'F': (110, 70, 120, 150),
            'G': (120, 155, 200, 165)
        }

        self.actualizar()

    def toggle(self):
        self.running = not self.running
        if self.running:
            self.actualizar()

    def actualizar(self):
        if not self.running:
            return

        # Convertir el número actual a binario de 4 bits (BCD)
        bcd_str = f"{self.contador:04b}" # Ej: "0101"
        
        # Actualizar textos del panel
        self.lbl_decimal.config(text=f"Dígito Decimal: {self.contador}")
        self.lbl_bcd.config(text=f"Código BCD (DCBA): {bcd_str}")

        self.canvas.delete("all")

        # --- 1. DIBUJAR LOS LEDS DE LAS LÍNEAS BCD (D, C, B, A) ---
        self.canvas.create_text(20, 320, text="Líneas BCD:", fill="white", font=("Arial", 10, "bold"), anchor="w")
        pos_x_leds = [60, 120, 180, 240]
        letras_bits = ['D (MSB)', 'C', 'B', 'A (LSB)']
        
        for i, bit in enumerate(bcd_str):
            x = pos_x_leds[i]
            color_led = "#50fa7b" if bit == "1" else "#222"
            outline_led = "#fff" if bit == "1" else "#444"
            
            # Dibujar el LED
            self.canvas.create_oval(x-15, 350, x+15, 380, fill=color_led, outline=outline_led, width=2)
            # Etiqueta del bit y su estado numérico
            self.canvas.create_text(x, 335, text=letras_bits[i], fill="#aaa", font=("Arial", 8))
            self.canvas.create_text(x, 365, text=bit, fill="black" if bit == "1" else "#666", font=("Arial", 10, "bold"))

        # --- 2. DIBUJAR EL DISPLAY DE 7 SEGMENTOS ---
        # Fondo del display
        self.canvas.create_rectangle(80, 30, 250, 290, fill="#1e1e1e", outline="#333", width=2)
        
        # Obtener el estado de encendido de los segmentos para el número actual
        estados_segmentos = self.tabla_7seg[self.contador]
        nombres_segmentos = ['A', 'B', 'C', 'D', 'E', 'F', 'G']

        for i, seg in enumerate(nombres_segmentos):
            x1, y1, x2, y2 = self.seg_coords[seg]
            activo = estados_segmentos[i]
            
            color_seg = "#ff5555" if activo else "#2a1010" # Rojo brillante vs Rojo muy apagado
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color_seg, outline="#121212")
            
            # Dibujar la letra pequeña del segmento como guía de estudio
            if not activo:
                cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
                self.canvas.create_text(cx, cy, text=seg, fill="#555", font=("Arial", 8))

        # Cuadro de conexión simulado (Decodificador BCD a 7 Seg)
        self.canvas.create_rectangle(280, 110, 390, 210, fill="#282a36", outline="#6272a4", width=2)
        self.canvas.create_text(335, 160, text="DECO\n74LS47", fill="#ffb86c", font=("Arial", 12, "bold"), justify="center")

        # Líneas estéticas de conexiones ficticias
        self.canvas.create_line(150, 290, 150, 310, fill="#444", arrow=tk.FIRST)
        self.canvas.create_line(335, 210, 335, 310, fill="#444")

        # Incrementar contador de 0 a 9 y reiniciar
        self.contador = (self.contador + 1) % 10

        # Cambiar el dígito cada 1200 milisegundos (1.2 segundos para alcanzar a leerlo bien)
        self.root.after(1200, self.actualizar)

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorBCD(root)
    root.mainloop()
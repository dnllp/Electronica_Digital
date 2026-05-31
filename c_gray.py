import tkinter as tk
import math

class EncoderAbsoluto:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Encoder Absoluto (3 Bits)")
        # Corregido: Dimensiones exactas sin texto extra que cause error
        self.root.geometry("800x500")
        self.root.configure(bg="#121212")

        self.angle = 0
        self.running = True

        # Datos de los 8 sectores (3 bits): [Binario, Gray]
        self.tabla = [
            ("000", "000"),  # 0° a 45°
            ("001", "001"),  # 45° a 90°
            ("010", "011"),  # 90° a 135°
            ("011", "010"),  # 135° a 180°
            ("100", "110"),  # 180° a 225°
            ("101", "111"),  # 225° a 270°
            ("110", "101"),  # 270° a 315°
            ("111", "100")   # 315° a 360°
        ]

        # Canvas para gráficos
        self.canvas = tk.Canvas(root, width=450, height=450, bg="#121212", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=30, pady=20)

        # Panel de información
        self.panel = tk.Frame(root, bg="#121212")
        self.panel.pack(side=tk.RIGHT, fill=tk.Y, padx=30, pady=40)

        self.lbl_angle = tk.Label(self.panel, text="Ángulo: 0°", font=("Arial", 16, "bold"), fg="#ffffff", bg="#121212")
        self.lbl_angle.pack(anchor="w", pady=10)

        self.lbl_bin = tk.Label(self.panel, text="Código Binario: 000", font=("Consolas", 16, "bold"), fg="#ff5555", bg="#121212")
        self.lbl_bin.pack(anchor="w", pady=5)

        self.lbl_gray = tk.Label(self.panel, text="Código Gray:   000", font=("Consolas", 16, "bold"), fg="#50fa7b", bg="#121212")
        self.lbl_gray.pack(anchor="w", pady=5)

        # Guía visual en el panel
        guia = ("\nCÓMO LEER EL DISCO:\n"
                "• Pista Exterior = Bit Menos Significativo (LSB)\n"
                "• Pista Central   = Bit Medio\n"
                "• Pista Interior  = Bit Más Significativo (MSB)\n"
                "• Franja Color    = '1' Lógico\n"
                "• Franja Negra    = '0' Lógico")
        tk.Label(self.panel, text=guia, font=("Arial", 10), fg="#aaaaaa", bg="#121212", justify="left").pack(anchor="w", pady=15)

        self.btn_pause = tk.Button(self.panel, text="Pausar / Girar", command=self.toggle, bg="#333", fg="white", font=("Arial", 10, "bold"))
        self.btn_pause.pack(anchor="w", pady=10)

        self.actualizar()

    def toggle(self):
        self.running = not self.running
        if self.running:
            self.actualizar()

    def dibujar_arco_sector(self, cx, cy, r_out, r_in, start_deg, extent_deg, color):
        puntos = []
        pasos = 15  # Más pasos para que los arcos se vean perfectamente redondos
        
        # Arco exterior
        for i in range(pasos + 1):
            a = math.radians(start_deg + (extent_deg * i / pasos))
            puntos.append((cx + r_out * math.cos(a), cy + r_out * math.sin(a)))
        # Arco interior (en reversa)
        for i in range(pasos, -1, -1):
            a = math.radians(start_deg + (extent_deg * i / pasos))
            puntos.append((cx + r_in * math.cos(a), cy + r_in * math.sin(a)))
        
        self.canvas.create_polygon(puntos, fill=color, outline="#121212", width=1)

    def actualizar(self):
        if not self.running:
            return

        self.angle = (self.angle + 1) % 360
        sector_actual = int(self.angle / 45)
        bin_val, gray_val = self.tabla[sector_actual]

        self.lbl_angle.config(text=f"Ángulo: {self.angle}° (Sector {sector_actual})")
        self.lbl_bin.config(text=f"Código Binario: {bin_val}")
        self.lbl_gray.config(text=f"Código Gray:   {gray_val}")

        self.canvas.delete("all")
        cx, cy = 225, 225

        # --- DIBUJAR EL DISCO CON LAS PISTAS DEL CÓDIGO GRAY ---
        radios = [(160, 125), (125, 90), (90, 55)] 
        colores_bits = ["#50fa7b", "#8be9fd", "#ffb86c"] 

        # Fondo base oscuro del disco
        self.canvas.create_oval(cx-160, cy-160, cx+160, cy+160, fill="#222222", outline="#444", width=2)

        # Dibujar los sectores '1' para cada una de las 3 pistas
        for s in range(8):
            angulo_inicio = s * 45 - self.angle - 90 
            g_bits = self.tabla[s][1] 

            for b in range(3):
                bit_actual = g_bits[2 - b] 
                if bit_actual == "1":
                    r_out, r_in = radios[b]
                    self.dibujar_arco_sector(cx, cy, r_out, r_in, angulo_inicio, 45, colores_bits[b])

        # Líneas divisorias de sectores fijas (para referencia visual del giro)
        for i in range(8):
            rad = math.radians(i * 45 - self.angle - 90)
            self.canvas.create_line(cx + 55 * math.cos(rad), cy + 55 * math.sin(rad),
                                    cx + 160 * math.cos(rad), cy + 160 * math.sin(rad), fill="#121212", width=2)

        # Centro del encoder (Eje)
        self.canvas.create_oval(cx-25, cy-25, cx+25, cy+25, fill="#ffffff", outline="#444")

        # --- LÍNEA DE SENSORES ÓPTICOS (FIJA ARRIBA) ---
        self.canvas.create_line(cx, cy - 40, cx, cy - 175, fill="#ff5555", width=3, dash=(4, 2))
        
        # Puntos indicadores de los sensores individuales
        for r_out, r_in in radios:
            r_medio = (r_out + r_in) / 2
            self.canvas.create_oval(cx-5, cy-r_medio-5, cx+5, cy-r_medio+5, fill="#ff5555", outline="white", width=1)

        self.canvas.create_text(cx, cy - 185, text="LÍNEA DE SENSORES", fill="#ff5555", font=("Arial", 10, "bold"))

        self.root.after(45, self.actualizar)

if __name__ == "__main__":
    root = tk.Tk()
    app = EncoderAbsoluto(root)
    root.mainloop()
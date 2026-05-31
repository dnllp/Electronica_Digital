import tkinter as tk

class SimuladorComplemento2:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador Teórico: Complemento a 2 (4 Bits)")
        self.root.geometry("820x520")
        self.root.configure(bg="#121212")

        # Empezamos en 0 (rango de 4 bits en Comp2 va de -8 a +7)
        self.valor_decimal = 0

        # Canvas para gráficos
        self.canvas = tk.Canvas(root, width=460, height=450, bg="#121212", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=20)

        # Panel explicativo dinámico
        self.panel = tk.Frame(root, bg="#121212")
        self.panel.pack(side=tk.RIGHT, fill=tk.Y, padx=20, pady=40)

        self.lbl_title = tk.Label(self.panel, text="COMPLEMENTO A 2", font=("Arial", 18, "bold"), fg="#ff79c6", bg="#121212")
        self.lbl_title.pack(anchor="w", pady=5)

        # Botones de control
        btn_frame = tk.Frame(self.panel, bg="#121212")
        btn_frame.pack(anchor="w", pady=10)
        
        self.btn_menos = tk.Button(btn_frame, text="  -1  ", command=lambda: self.cambiar_valor(-1), bg="#ff5555", fg="black", font=("Arial", 11, "bold"))
        self.btn_menos.pack(side=tk.LEFT, padx=5)
        
        self.btn_mas = tk.Button(btn_frame, text="  +1  ", command=lambda: self.cambiar_valor(1), bg="#50fa7b", fg="black", font=("Arial", 11, "bold"))
        self.btn_mas.pack(side=tk.LEFT, padx=5)

        # Explicación dinámica de lo que se ve en pantalla
        self.lbl_explicacion = tk.Label(self.panel, text="", font=("Arial", 10, "italic"), fg="#aaaaaa", bg="#121212", justify="left", wraplength=280)
        self.lbl_explicacion.pack(anchor="w", pady=15)

        self.actualizar_render()

    def cambiar_valor(self, paso):
        # Restringir el rango para 4 bits en Complemento a 2: [-8 a +7]
        nuevo_valor = self.valor_decimal + paso
        if -8 <= nuevo_valor <= 7:
            self.valor_decimal = nuevo_valor
            self.actualizar_render()

    def obtener_binario_comp2(self, num):
        # Convierte el número decimal a su representación estricta en complemento a 2 de 4 bits
        if num >= 0:
            return f"{num:04b}"
        else:
            # Si es negativo, calculamos el valor binario sumándolo a 2^4 (16)
            return f"{(16 + num):04b}"

    def actualizar_render(self):
        self.canvas.delete("all")
        
        bin_str = self.obtener_binario_comp2(self.valor_decimal)
        
        # --- 1. DIBUJAR LOS CASILLEROS DE LOS BITS ---
        start_x = 60
        y_pos = 180
        box_w, box_h = 70, 80

        # Pesos de los bits en Complemento a 2 para 4 bits: -8, 4, 2, 1
        pesos = ["-8", "4", "2", "1"]
        colores_cajas = ["#ff5555", "#44475a", "#44475a", "#44475a"] # Rojo para el bit de signo

        self.canvas.create_text(220, 50, text=f"Decimal Actual: {self.valor_decimal}", fill="white", font=("Arial", 20, "bold"))

        for i, bit in enumerate(bin_str):
            x1 = start_x + (i * (box_w + 15))
            y1 = y_pos
            x2 = x1 + box_w
            y2 = y1 + box_h

            # Dibujar casilla del bit
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=colores_cajas[i], outline="#6272a4", width=2)
            # Dibujar el bit (0 o 1)
            self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text=bit, fill="white", font=("Consolas", 32, "bold"))
            # Dibujar el peso matemático del bit arriba
            self.canvas.create_text((x1+x2)/2, y1 - 20, text=f"Peso: {pesos[i]}", fill="#ffb86c" if i==0 else "#8be9fd", font=("Arial", 10, "bold"))

        # --- 2. MOSTRAR LA ECUACIÓN MATEMÁTICA REAL ---
        # Demostración: multiplicamos cada bit por su peso
        b3, b2, b1, b0 = int(bin_str[0]), int(bin_str[1]), int(bin_str[2]), int(bin_str[3])
        sub_total_msb = b3 * (-8)
        ecuacion_texto = f"Operación Física del Circuito:\n({b3} × -8) + ({b2} × 4) + ({b1} × 2) + ({b0} × 1)\n\n= {sub_total_msb} + {b2*4} + {b1*2} + {b0*1} = {self.valor_decimal}"
        
        self.canvas.create_text(220, 340, text=ecuacion_texto, fill="#50fa7b", font=("Consolas", 12, "bold"), justify="center")

        # --- 3. ACTUALIZAR TEXTO EXPLICATIVO DEL PANEL LATERAL ---
        if self.valor_decimal == 0:
            txt = "El cero absoluto. Todos los bits apagados. El bit de signo (-8) está en 0, indicando que no es negativo."
        elif self.valor_decimal > 0:
            txt = f"Número Positivo ({self.valor_decimal}):\nObserva que el bit de signo (Peso: -8) está apagado (0).\n\nFunciona exactamente igual que el binario convencional que ya conoces."
        elif self.valor_decimal == -1:
            txt = "¡EL CASO CLAVE: -1 es 1111!\n\n¿Por qué? Explícalo así: El bit de signo aporta -8. Para llegar a -1, necesitas sumarle +7. ¿Cómo sumas 7 con los demás bits? Encendiendo el 4, el 2 y el 1 (-8 + 4 + 2 + 1 = -1)."
        elif self.valor_decimal == -8:
            txt = "MÁXIMO NEGATIVO (-8):\nEs el límite inferior para 4 bits. Solo encendemos el bit de signo (-8) y apagamos el resto. No necesitas trucos matemáticos extraños, ¡el peso del bit lo hace directo!"
        else:
            txt = f"Número Negativo ({self.valor_decimal}):\nEl bit de signo está encendido (1), aportando -8 al circuito. Los demás bits positivos mitigan ese valor negativo hasta alcanzar el {self.valor_decimal} deseado."

        self.lbl_explicacion.config(text=txt)

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorComplemento2(root)
    root.mainloop()
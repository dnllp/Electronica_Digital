import tkinter as tk
import random

class SimuladorParidad:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Detección de Errores: Bit de Paridad")
        self.root.geometry("820x520")
        self.root.configure(bg="#121212")

        # Configuración inicial: datos de 4 bits + 1 de paridad
        self.datos_origen = [1, 0, 1, 1] # Datos a enviar
        self.bit_paridad = 0
        self.datos_recibidos = list(self.datos_origen)
        self.paridad_recibida = 0
        
        # Tipo de paridad por defecto: True = PAR, False = IMPAR
        self.paridad_par = True 
        
        # Canvas para el diagrama del circuito
        self.canvas = tk.Canvas(root, width=500, height=480, bg="#121212", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=20)

        # Panel explicativo lateral
        self.panel = tk.Frame(root, bg="#121212")
        self.panel.pack(side=tk.RIGHT, fill=tk.Y, padx=20, pady=40)

        self.lbl_title = tk.Label(self.panel, text="DETECCIÓN POR PARIDAD", font=("Arial", 16, "bold"), fg="#ffb86c", bg="#121212")
        self.lbl_title.pack(anchor="w", pady=5)

        # Botón para alternar tipo de paridad
        self.btn_tipo = tk.Button(self.panel, text="Tipo: PARIDAD PAR", command=self.cambiar_tipo_paridad, bg="#6272a4", fg="white", font=("Arial", 10, "bold"))
        self.btn_tipo.pack(anchor="w", pady=10)

        # Notas teóricas para tu clase
        nota = ("\nINSTRUCCIONES:\n"
                "1. Mira cómo el EMISOR calcula el Bit de Paridad.\n"
                "2. ¡HAZ CLIC en los bits del CANAL para sabotearlos!\n"
                "3. Observa cómo el RECEPTOR detecta el cambio.\n\n"
                "LÍMITE TEÓRICO:\n"
                "• La paridad simple SOLO detecta un número IMPAR de errores (1 bit alterado, 3 bits, etc.).\n"
                "• Si cambias 2 bits a la vez, el sistema se confunde y no detecta el error.")
        self.lbl_nota = tk.Label(self.panel, text=nota, font=("Arial", 10), fg="#aaa", bg="#121212", justify="left", wraplength=260)
        self.lbl_nota.pack(anchor="w", pady=10)

        self.btn_reset = tk.Button(self.panel, text="Reiniciar Transmisión", command=self.reiniciar, bg="#333", fg="white", font=("Arial", 10))
        self.btn_reset.pack(anchor="w", pady=5)

        # Escuchar clics en el canvas para alterar los bits
        self.canvas.bind("<Button-1>", self.detectar_clic_bits)

        self.calcular_y_actualizar()

    def cambiar_tipo_paridad(self):
        self.paridad_par = not self.paridad_par
        self.btn_tipo.config(text="Tipo: PARIDAD PAR" if self.paridad_par else "Tipo: PARIDAD IMPAR")
        self.reiniciar()

    def reiniciar(self):
        self.datos_origen = [random.randint(0, 1) for _ in range(4)]
        self.datos_recibidos = list(self.datos_origen)
        self.calcular_y_actualizar()

    def calcular_y_actualizar(self):
        # 1. Calcular paridad en el Emisor (Contar cuántos '1' hay en origen)
        unos_origen = self.datos_origen.count(1)
        if self.paridad_par:
            # Paridad PAR: El bit de paridad se asegura de que el total de unos sea par
            self.bit_paridad = 1 if unos_origen % 2 != 0 else 0
        else:
            # Paridad IMPAR: El bit de paridad se asegura de que el total de unos sea impar
            self.bit_paridad = 1 if unos_origen % 2 == 0 else 0

        # 2. El receptor analiza lo que llegó (Datos recibidos + la paridad que llegó)
        unos_recibidos = self.datos_recibidos.count(1)
        
        # Verificar concordancia
        if self.paridad_par:
            error_detectado = (unos_recibidos + self.paridad_recibida) % 2 != 0
        else:
            error_detectado = (unos_recibidos + self.paridad_recibida) % 2 == 0

        self.dibujar_sistema(error_detectado)

    def detectar_clic_bits(self, event):
        # Coordenadas de las cajas en el "Canal" de transmisión para poder hacerles clic
        start_x = 70
        box_w = 40
        y_pos = 210

        # Detectar si el clic fue en alguno de los 4 bits de datos
        for i in range(4):
            x1 = start_x + (i * (box_w + 10))
            if x1 <= event.x <= x1 + box_w and y_pos <= event.y <= y_pos + 35:
                self.datos_recibidos[i] = 1 - self.datos_recibidos[i] # Invertir bit (0->1 o 1->0)
                self.calcular_y_actualizar()
                return

        # Detectar si el clic fue en el bit de paridad en el canal
        x1_p = start_x + (4 * (box_w + 10)) + 15
        if x1_p <= event.x <= x1_p + box_w and y_pos <= event.y <= y_pos + 35:
            self.paridad_recibida = 1 - self.paridad_recibida
            self.calcular_y_actualizar()

    def dibujar_sistema(self, error_detectado):
        self.canvas.delete("all")
        
        # --- BLOQUES PRINCIPALES ---
        # Bloque Emisor (Generador de paridad)
        self.canvas.create_rectangle(30, 40, 470, 110, fill="#1e1e1e", outline="#6272a4", width=2)
        self.canvas.create_text(250, 55, text="BLOQUE EMISOR (Transmisor)", fill="#8be9fd", font=("Arial", 10, "bold"))
        
        # Bloque Canal (El cable donde puede ocurrir ruido)
        self.canvas.create_rectangle(30, 180, 470, 280, fill="#282a36", outline="#444", width=1)
        self.canvas.create_text(250, 195, text="CANAL DE TRANSMISIÓN (Haz clic en los bits para alterarlos)", fill="#ffb86c", font=("Arial", 9, "italic"))

        # Bloque Receptor (Verificador de paridad)
        color_receptor = "#ff5555" if error_detectado else "#50fa7b"
        self.canvas.create_rectangle(30, 350, 470, 440, fill="#1e1e1e", outline=color_receptor, width=2)
        self.canvas.create_text(250, 365, text="BLOQUE RECEPTOR (Detector de errores)", fill=color_receptor, font=("Arial", 10, "bold"))

        # --- DIBUJAR BITS EN CADA ETAPA ---
        start_x = 70
        box_w, box_h = 40, 35

        # Sincronizar la paridad del canal si no se ha alterado manualmente
        if self.datos_recibidos == self.datos_origen and not hasattr(self, 'manual_p'):
            self.paridad_recibida = self.bit_paridad

        for i in range(4):
            # 1. Origen
            x = start_x + (i * (box_w + 10))
            self.canvas.create_rectangle(x, 70, x+box_w, 70+box_h, fill="#444", outline="#aaa")
            self.canvas.create_text(x+20, 87, text=str(self.datos_origen[i]), fill="white", font=("Consolas", 12, "bold"))
            
            # Líneas de flujo Emisor -> Canal
            self.canvas.create_line(x+20, 105, x+20, 210, fill="#555", arrow=tk.LAST)

            # 2. Canal (Bits alterables)
            alterado = self.datos_origen[i] != self.datos_recibidos[i]
            color_caja = "#ff5555" if alterado else "#282a36"
            text_color = "white" if alterado else "#ffb86c"
            self.canvas.create_rectangle(x, 210, x+box_w, 210+box_h, fill=color_caja, outline="white" if alterado else "#666", width=2 if alterado else 1)
            self.canvas.create_text(x+20, 227, text=str(self.datos_recibidos[i]), fill=text_color, font=("Consolas", 14, "bold"))

            # Líneas de flujo Canal -> Receptor
            self.canvas.create_line(x+20, 245, x+20, 380, fill="#555", arrow=tk.LAST)

            # 3. Destino
            self.canvas.create_rectangle(x, 380, x+box_w, 380+box_h, fill="#444", outline="#aaa")
            self.canvas.create_text(x+20, 397, text=str(self.datos_recibidos[i]), fill="white", font=("Consolas", 12, "bold"))

        # --- SECCIÓN DEL BIT DE PARIDAD ---
        x_p = start_x + (4 * (box_w + 10)) + 15
        
        # Paridad en el Emisor
        self.canvas.create_rectangle(x_p, 70, x_p+box_w, 70+box_h, fill="#bd93f9", outline="white")
        self.canvas.create_text(x_p+20, 87, text=str(self.bit_paridad), fill="black", font=("Consolas", 12, "bold"))
        self.canvas.create_text(x_p+20, 62, text="P", fill="#bd93f9", font=("Arial", 9, "bold"))
        self.canvas.create_line(x_p+20, 105, x_p+20, 210, fill="#bd93f9", arrow=tk.LAST)

        # Paridad en el Canal
        p_alterada = self.bit_paridad != self.paridad_recibida
        color_p_caja = "#ff5555" if p_alterada else "#bd93f9"
        self.canvas.create_rectangle(x_p, 210, x_p+box_w, 210+box_h, fill=color_p_caja, outline="white", width=2 if p_alterada else 1)
        self.canvas.create_text(x_p+20, 227, text=str(self.paridad_recibida), fill="white" if p_alterada else "black", font=("Consolas", 14, "bold"))
        self.canvas.create_line(x_p+20, 245, x_p+20, 380, fill="#bd93f9", arrow=tk.LAST)

        # Paridad en el Receptor
        self.canvas.create_rectangle(x_p, 380, x_p+box_w, 380+box_h, fill="#bd93f9", outline="white")
        self.canvas.create_text(x_p+20, 397, text=str(self.paridad_recibida), fill="black", font=("Consolas", 12, "bold"))

        # --- ETICUETA DE DIAGNÓSTICO EN EL RECEPTOR ---
        if error_detectado:
            self.canvas.create_rectangle(140, 422, 340, 438, fill="#ff5555", outline="")
            self.canvas.create_text(240, 430, text="❌ ¡ERROR DE PARIDAD DETECTADO!", fill="white", font=("Arial", 9, "bold"))
        else:
            # Comprobar si hay un error oculto (2 bits cambiados)
            if self.datos_origen != self.datos_recibidos or self.bit_paridad != self.paridad_recibida:
                self.canvas.create_rectangle(80, 422, 400, 438, fill="#ffb86c", outline="")
                self.canvas.create_text(240, 430, text="⚠️ ERROR TRÁGICO: Cambiaron 2 bits. ¡Incapaz de detectar!", fill="black", font=("Arial", 8, "bold"))
            else:
                self.canvas.create_rectangle(140, 422, 340, 438, fill="#50fa7b", outline="")
                self.canvas.create_text(240, 430, text="✅ DATOS OK / SIN ERRORES", fill="black", font=("Arial", 9, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorParidad(root)
    root.mainloop()
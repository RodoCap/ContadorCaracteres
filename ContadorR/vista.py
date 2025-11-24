import customtkinter as ctk

class VistaContador(ctk.CTk):
    def __init__(self, controlador):
        super().__init__()

        self.controlador = controlador

        # Configuración de la ventana
        self.title("Contador de caracteres")
        self.geometry("400x300")
        self.resizable(False, False)

        # Widgets
        self.crear_widgets()

    def crear_widgets(self):
        # Etiqueta de título
        self.label_texto = ctk.CTkLabel(self, text="Escribe tu texto:")
        self.label_texto.pack(pady=10)

        # Cuadro de texto
        self.entrada = ctk.CTkTextbox(self, height=100, width=300)
        self.entrada.pack(pady=5)

        # Resultado
        self.resultado = ctk.CTkLabel(self, text="Caracteres: 0", font=("Arial", 14, "bold"))
        self.resultado.pack(pady=10)

        # Frame para los botones
        frame_botones = ctk.CTkFrame(self)
        frame_botones.pack(pady=10)

        # Botones
        self.boton_contar = ctk.CTkButton(
            frame_botones, text="Contar", command=self.controlador.contar_caracteres
        )
        self.boton_contar.grid(row=0, column=0, padx=8)

        self.boton_limpiar = ctk.CTkButton(
            frame_botones, text="Limpiar", fg_color="#F52727", hover_color="#D31E1E",
            command=self.controlador.limpiar
        )
        self.boton_limpiar.grid(row=0, column=1, padx=8)

    # Métodos auxiliares para actualizar la vista
    def obtener_texto(self):
        return self.entrada.get("1.0", "end-1c")

    def mostrar_conteo(self, cantidad):
        self.resultado.configure(text=f"Caracteres: {cantidad}")

    def limpiar_campos(self):
        self.entrada.delete("1.0", "end")
        self.resultado.configure(text="Caracteres: 0")

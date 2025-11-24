from vista import VistaContador

class Controlador:
    def __init__(self):
        self.vista = VistaContador(self)

    def contar_caracteres(self):
        texto = self.vista.obtener_texto()
        cantidad = len(texto)
        self.vista.mostrar_conteo(cantidad)

    def limpiar(self):
        self.vista.limpiar_campos()

    def ejecutar(self):
        self.vista.mainloop()

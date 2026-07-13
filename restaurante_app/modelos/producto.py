class Producto:
    def __init__(self, nombre, categoria, precio, disponible=True):
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio
        self.disponible = disponible

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, value):
        if not value:
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = value

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, value):
        if value <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        self._precio = value

    def mostrar_informacion(self):
        return f"Producto: {self._nombre} | Cat: {self._categoria} | Precio: ${self._precio:.2f} | Disp: {'Sí' if self.disponible else 'No'}"
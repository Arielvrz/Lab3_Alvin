class Credito:
    def _init_(self, monto, tasa):
        self.monto = monto
        self.tasa = tasa

    def _str_(self):
        return f"Credito(monto): ${self.monto}, tasa: {self.tasa*100}%"

class Cliente:
    def _init_(self, nombre, ingresos):
        self.nombre = nombre
        self.__ingresos = ingresos
        self.creditos = []
    def asignar_credito(self, credito):
        self.creditos.append(credito)

CL01 = Cliente("Ana Lopez", 2000)
CR01 = Credito(1000, 0.10)
CL01.asignar_credito(CR01)
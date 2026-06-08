# Definición de la clase

class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Carrera: {self.carrera}")

    def estudiar(self):
        print(f"{self.nombre} está estudiando.")


# Creación de objetos

estudiante1 = Estudiante("Naomi", 21, "Derecho")
estudiante2 = Estudiante("Leonardo", 25, "Ingeniería")

# Uso de los métodos

estudiante1.mostrar_datos()
estudiante1.estudiar()

print("------------------")

estudiante2.mostrar_datos()
estudiante2.estudiar()
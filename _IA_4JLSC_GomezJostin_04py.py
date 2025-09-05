# Simulacion de ejecuciones para Figuras Geometricas (POO)

PI = 3.141592653589793

class figuraGeometrica:
    def descripccion(self):
        return "Esta es una figura geometrica"
    def area(self):
        return 0.0

class cuadrilatero(figuraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def descripccion(self):
        return "cuadrilatero"
    def area(self):
        return self.base * self.altura

class triangulo(figuraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def descripccion(self):
        return "triangulo"
    def area(self):
        return (self.base * self.altura) / 2.0

class circulo(figuraGeometrica):
    def __init__(self, radio):
        self.radio = radio
    def descripccion(self):
        return "circulo"
    def area(self):
        return PI * (self.radio ** 2)

def simulacion():
    print("=== SIMULACION DE EJECUCIONES ===\n")

    # Casos de prueba
    casos = [
        ("1", {"base": 5, "altura": 10}),   # Cuadrilatero
        ("2", {"base": 8, "altura": 6}),    # Triangulo
        ("3", {"radio": 7}),                # Circulo
    ]

    for opcion, datos in casos:
        print("selecciona una figura geometrica")
        print("1. cuadrilatero")
        print("2. triangulo")
        print("3. circulo")
        print(f"ingresa un valor 1) {opcion}")

        if opcion == "1":
            base = datos["base"]; altura = datos["altura"]
            print("ingresa el valor de la base:", base)
            print("ingresa el valor de la altura:", altura)
            figura = cuadrilatero(base, altura)

        elif opcion == "2":
            base = datos["base"]; altura = datos["altura"]
            print("ingresa el valor de la base:", base)
            print("ingresa el valor de la altura:", altura)
            figura = triangulo(base, altura)

        elif opcion == "3":
            radio = datos["radio"]
            print("ingresa el valor del radio:", radio)
            figura = circulo(radio)

        else:
            print("opcion no valida")
            continue

        print("la figura seleccionada es:", figura.descripccion())
        print(f"el area es:{figura.area():.2f}")
        print()

if __name__ == "__main__":
    simulacion()

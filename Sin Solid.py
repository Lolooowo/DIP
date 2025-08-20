class Perro:
    def hacer_sonido(self):
        print(" Guau guau!")

class Dueno:
    def __init__(self):
        self.perro = Perro()

    def llamar_perro(self):
        self.perro.hacer_sonido()




Persona = Dueno()
Persona.llamar_perro()
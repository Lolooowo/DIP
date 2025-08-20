class Animal:
    def hacerSonido(self):
        pass

class Perro(Animal):
    def hacerSonido(self):
        print("GUAU")
class Gato(Animal):
    def hacerSonido(self):
        print("MIAU")
class Dueno(Animal):
    def __init__(self, mascota:Animal):
        self.mascota = mascota
    def llamarMascota(self):
        self.mascota.hacerSonido()

Persona1 = Dueno(Perro())
Persona2 = Dueno(Gato())

Persona1.llamarMascota()
Persona2.llamarMascota()
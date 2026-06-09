# Ejercicio 5

from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo= pyfiglet.figlet_format("Andrea")
print(Fore.BLUE + titulo + Style.RESET_ALL)


print(Fore.MAGENTA + "Texto en color ROSA")

class Fabrica():
    def __init__(self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio

class Moto(Fabrica):
    def cantidad(self):
        print("🏍️La cantidad de llantas: { }\n El color es: {}\nEl precio es: {}".format(
            self._llantas, self._color, self._precio))

class Carro(Fabrica):
    def cantidad(self):
        print("🏎️La cantidad de llantas: { }\n El color es: {}\nEl precio es: {}".format(
            self._llantas, self._color, self._precio))

print("OBJETO = moto🏍️")
moto = Moto(2, "Gris", "Q.200")
moto.cantidad()

print("OBJETO = carro🏎️")
carro = Carro(4, "Corinto", "Q.600")
carro.cantidad()
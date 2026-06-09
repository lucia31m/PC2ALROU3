# Ejercicio 3

from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo= pyfiglet.figlet_format("Andrea")
print(Fore.BLUE + titulo + Style.RESET_ALL)


print(Fore.MAGENTA + "Texto en color ROSA")

# Creacion de la clase
class Persona:
    def __init__(self, n, e):
        self.nombre = n
        self.edad = e

    def cumpleaños(self):
        self.edad += 1


p = Persona(input("👩Ingrese nombre:  "), int(input("Ingrese edad: ")))

p.cumpleaños()
p.cumpleaños()

print(f"{p.nombre} cumple {p.edad} años🎂")
# Ejercicios python
# Ejercicio 2

from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo= pyfiglet.figlet_format("Andrea")
print(Fore.BLUE + titulo + Style.RESET_ALL)


print(Fore.MAGENTA + "Texto en color ROSA")

class Estudiante():
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def imprimir(self):
        print(f"👩Nombre: {self.nombre} \n📄Nota: {self.nota}")

    def resultados(self):
        if self.nota >= 60:
            print("¡Has aprobado✅!")
        else:
            print("¡Has reprobado❌!")

# Crear el primer objeto Estudiante
estudiante1 = Estudiante("Lucia", 60)
estudiante1.imprimir()
estudiante1.resultados()
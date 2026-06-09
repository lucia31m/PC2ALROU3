from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo= pyfiglet.figlet_format("Andrea")
print(Fore.BLUE + titulo + Style.RESET_ALL)


print(Fore.MAGENTA + "Texto en color ROSA")



class Alumno:
    def __init__(self, nombre, promedio):
        self.nombre = nombre
        self.promedio = promedio

    def obtener_nombre(self):
        return self.nombre

    def obtener_promedio(self):
        return self.promedio

    def cambiar_promedio(self, nuevo_promedio):
        self.promedio = nuevo_promedio
        self.promedio = nuevo_promedio

nombre_ingresado = input("😺Ingrese el nombre del alumno:  ")
promedio_ingresado = float(input("📑Ingrese el promedio del alumno: "))
alumno1 = Alumno(nombre_ingresado, promedio_ingresado)

print("👩Nombre del alumno: ", alumno1.obtener_nombre())
print("📑Promedio del alumno: ", alumno1.obtener_promedio())

nuevo_promedio = float(input("📄Ingrese un nuevo promedio para el alumno: "))
alumno1.cambiar_promedio(nuevo_promedio)

print("Nuevo promedio actualizado: ", alumno1.obtener_promedio)
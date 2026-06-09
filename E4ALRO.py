# Ejercicio 4

from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo= pyfiglet.figlet_format("Andrea")
print(Fore.BLUE + titulo + Style.RESET_ALL)


print(Fore.MAGENTA + "Texto en color ROSA")

class Calculadora():
    def __init__(self, num1, num2):
        self._num1 = num1
        self._num2 = num2

    def suma(self):
        resultado = self._num1 + self._num2
        print(f"📠El resultado de la suma es:  {self._num1} + {self._num2} = {resultado} " )

    def resta(self):
        resultado = self._num1 - self._num2
        print(f"📠El resultado de la resta es:  {self._num1} - {self._num2} = {resultado} " )

    def Division(self):
        resultado = self._num1 // self._num2
        print(f"📠El resultado de la resta es:  {self._num1} // {self._num2} = {resultado} ")

    def multiplicacion(self):
        resultado = self._num1 * self._num2
        print(f"📠El resultado de la resta es:  {self._num1} * {self._num2} = {resultado} ")

operacion = Calculadora(16, 8)
operacion.suma()

operacion = Calculadora(11, 3)
operacion.resta()

operacion = Calculadora(48, 2)
operacion.Division()

operacion = Calculadora(3, 8)
operacion.multiplicacion()
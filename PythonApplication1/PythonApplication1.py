class calculadora:
   def __init__(self, num1, num2):
       self.num1=num1
       self.num2=num2
   def restar(self):
        return self.num1 - self.num2
   def sumar(self):
        return self.num1 + self.num2
   def multiplicar(self):
        return self.num1 * self.num2
   def division(self):
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            return "Error: Division en cero"
while True:
    try:
       num1 = float(input("Ingrese el primer número: "))
       num2 = float(input("Ingrese el segundo número: "))
       operacion = input("Ingrese la operación a realizar (-, +, *, /): ")

       if operacion == "salir":
           print("¡hasta la proxima...!")
           break

       calc = calculadora(num1, num2)

       if operacion == "-":
           print("Resultado:", calc.restar())
       elif operacion == "+":
           print("Resultado:", calc.sumar())
       elif operacion == "*":
           print("Resultado:", calc.multiplicar())
       elif operacion == "/":
           print("Resultado:", calc.division())
       else:
           print("Operación no válida")   
    except ValueError:
        print("Error: Entrada no válida. Por favor, ingrese números válidos.")
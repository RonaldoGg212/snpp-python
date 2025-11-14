class Calculadora :
    #atributos¿?
    n1,n2 = None , None
    #constructor
    def __init__(self):
        self.n1 = 0
        self.n2 = 0
        
    def cargarNumeros(self,x,y):
        self.n1 = x
        self.n2 = y
        
    def sumar(self):
            return self.n1 + self.n2
     
     #CalculadoraCientifica heredada de Calculadora
class CalculadoraCientifica (Calculadora):
     '''Hereda de Calculadora , implementa
    factorial , raiz cuadrada y potencia'''   
     def __init__(self):
          super()
     def factorial(self):
         ac = 1 
         for x in range(1,(self.n1+1)):
             ac = ac * x
             
             return ac
     def calcularPotencia(self,base, exponente):
             return base ** exponente
     def calculadoraPotencial
        
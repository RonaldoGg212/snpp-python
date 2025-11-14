import os
claves= {"admin":"12345", "Ronaldo":"abc"}
user = input("Ingrese usuario: ")
password = input("Ingrese constraseña: ")
intento= 0
if user in claves:
        
    print("Usuario Existente")
    while True:
            if claves [user] == password:
                print("Acceso Correcto")
                break
            else :
                intento +=1 
            
            if intento > 3 :
                print("Demasiados Intentos")
                break
            os.system("cls")
            print("Error de Contraseña")
            password = input(f"Intento {intento} de 3. Ingrese Nuevamente la Contraseña: ")
    
else :
  print("Usuariio Inexistente")

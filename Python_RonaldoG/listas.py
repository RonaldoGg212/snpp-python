calificaciones = [1,2,3,4,5]
nombres = ["Ronaldo", "Camila","Fernanda" ,"Pablo","Tania"]
listas_variadas = [True , 10.5, "abc" , [0,1,1]]

print("Calificacion :" , calificaciones[-2])
print("Lista dentro de otra " , listas_variadas[3][0])
print("Imprimir un rango o slices", nombres[1:2])
print(listas_variadas)

#agregar elementos a una lista
nombres.append("Anibal")
print(nombres)
#remover elementos de una lista
nombres.remove("Fernanda")
print(nombres)
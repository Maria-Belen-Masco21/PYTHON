#Metodos De Listas

numeros = [1,2,3,4,5]

#Adicionar elementos a una lista
numeros.append(6)
print(numeros)
#Insertar 
numeros.insert(0, -1)
print(numeros)

numeros.insert(1, 0)
print(numeros)

#Eliminar un elemento en su primera aparicion
numeros.remove(1)
print(numeros)
#verificar si un elemento se encuentra en la lista
print(4 in numeros)
#tamaño de lista
print(len(numeros))

#elimina el contenido de la lista
numeros.clear()


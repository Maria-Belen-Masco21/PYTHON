#Diccionario -> Almacen a pares de clave-valor
mi_diccionario = {'nombre':'Bruno Diaz','edad':25,'ciudad':'La paz'}
print(mi_diccionario)

#Acceder a un valor 
print(mi_diccionario['nombre'])
print(mi_diccionario['ciudad'])

#Agregar elementos
mi_diccionario['profesion'] = 'ingeniero'
print(mi_diccionario)

#eliminar un elemento
del mi_diccionario['ciudad']
print(mi_diccionario)

#Obtener claves del diccionario
print(mi_diccionario.keys())

#Obtener valores de l diccionario
print(mi_diccionario.values())

#verificar si una clave existe
if 'ciudad' in mi_diccionario:
    print("clave encontrada")
    
#Recorrido de un diccionario
for clave, valor in mi_diccionario.items():
    print("[clave: ]",clave,"[valor: ]",valor)
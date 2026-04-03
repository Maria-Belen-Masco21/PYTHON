#funciones - son bloques de codigo que realiza una tarea especifica y que son reutilizable

#funcion sin parametros ni devolucion de valor
def saludar():
    print("Hola, Bienvenidos al curso de python")
    
    
#funcion con parametros
def saludo(nombre):
    print("Hola"+nombre+"Bienvenido a clases")

#funcion que devuelve valores
def suma(a, b):
    return a + b
#establecer valores por defecto para los parametros de una funcion
def bienvenida(nombre="Estudiante"):
    print("Bienvenido ", nombre)
    
#funcion con argumentos variables
def sumador(*args):
    return sum(args)

#llamada a la funcion
print(sumador[1,2,3,4,5])
print(sumador[4,5,6])
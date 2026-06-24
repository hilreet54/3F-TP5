# Practica 5
# Crear una tupla con los meses del año
# Pedir números al usuario
# Controlar si el numero esta entre 1 y la longitud máxima de la tupla, mostrar el contenido de esa posición sino mostrar un mensaje de error. 
# El programa termina cuando el usuario introduce un cero.



# genero la lista de meses del año en una tupla
meses = ("Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre")

# procesar la informacion 

control = True

while control:
# Pedir un numero al usuario
	entrada = input("Ingrese un numero (0 para finalizar): ")

	if entrada.isdigit():
    
		numero = int(entrada)
		# Verificar si el numero es 0 para finalizar el programa 
        
		if numero == 0:
			
			print("Programa finalizado.")

			control = False

		else:
		
			largo =	len(meses)	
	
			# Verificar si el numero ingresado esta dentro del largo de la tupla 
			if 1 <= numero <= largo:
			
				print("El mes correspondiente es:", meses[numero - 1])

			else:
           	
				print(f"Error: debe ingresar un numero entre 1 y ", largo)

	else:

		print("Error: debe ingresar un numero entero.")



# Funciones de validación

def validar_texto(dato):
    return isinstance (dato, str) != ""

def validar_clasificacion(dato):
    return dato in ("A", "B", "C")

def validar_entero(dato):
    return isinstance (dato, int) > 0

def validar_idioma(dato):
    return dato in ("español", "ingles")

def validar_sn(dato):
    return dato in ("s","n")

# Funciones de lectura

def leer_opcion():
    while True:
        entrada = input("Ingrese opción: ")
        try:
            opcion = int(entrada)
        except ValueError:
            print("Debe seleccionar una opción válida.")
            continue
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida.")
            return opcion
#opcion 1 - cupos por genero
def cupos_genero(genero, peliculas, cartelera):
    tipo_genero = genero.lower()
    total_cupos = 0

    for codigo_cupos in peliculas:
        tipo_genero.lower() == genero
        cupos_disponibles = cartelera[codigo_cupos][1]
        total_cupos += cupos_disponibles

    print(f"El total de cupos disponibles es: {total_cupos}")

#opcion 2 - busqueda de peliculas por rango de precio

def busqueda_precio(p_min, p_max, peliculas, cartelera):
    resultados = []

    for codigo_pelicula in cartelera:
        precio = cartelera[codigo_pelicula][0]
        cupos = cartelera[codigo_pelicula][1]
        if p_min <= precio <= p_max and cupos != 0:
            titulo_pelicula = peliculas[codigo_pelicula][0]
            resultados.append(f"{titulo_pelicula} -- {codigo_pelicula}")
    resultados.sort()

    if len(resultados) == 0:
        print("No hay peliculas en ese rango de precios.")
    else:
        print(f"Las peliculas encontradas son: {resultados}")


def leer_rango_precios():
    while True:
        try: 
            p_min = int(input("Ingrese precio minimo: "))
            p_max = int(input("Ingrese precio máximo: "))
        except ValueError:
            print("Debe ingresar valores enteros.")
            continue

        if p_min >= 0 and p_max >= 0 and p_min <= p_max:
            return p_min,p_max
        else:
            print("Debe ingresar valores enteros. ")

#opcion 3 -- Actualizar precio de peliculas
def buscar_codigo(codigo,peliculas):
    codigo_normal = codigo.upper()
    for codigo_pelicula in peliculas:
        if codigo_pelicula.upper() == codigo_normal:
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, peliculas, cartelera):
    if buscar_codigo(codigo, peliculas):
        cartelera[codigo][0] = nuevo_precio
        return True
    else:
        return False
    
def leer_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Debe ingresar un valor entero.")
            continue
        if valor > 0:
            return valor
        else:
            print("Debe ingresar un valor entero mayor a cero.")
def gestionar_actualizacion_precio(peliculas,cartelera):
    continuar = "s"
    while True:
        codigo = input("Ingrese el codigo de la pelicula: ")
        nuevo_precio = leer_entero_positivo("Ingrese nuevo precio: ")

        actualizado = actualizar_precio(codigo,nuevo_precio,peliculas,cartelera)
        if actualizado:
            print("Precio actualizado.")

        else:
            print("El código no existe.")
            continuar = input("¿Desea actualizar otro precio? (s/n): ")


#opcion 4 -- Agregar pelicula

def validar_codigo_nuevo(codigo,peliculas):
    return codigo.strip() != "" and not buscar_codigo(codigo, peliculas)

def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_genero(genero):
    return genero in ("drama", "acción","documental", "comedia", "thriller", "ciencia ficción")
def validar_duracion(duracion):
    return isinstance(duracion, int) and duracion > 0

def validar_precio(precio):
    return isinstance(precio, int) and precio > 0 

def validar_cupos(cupos):
    return isinstance(cupos, int) and cupos >= 0

def validar_sn(es_3d):
    return es_3d in ("s","n")

def validar_idioma(idioma):
    return idioma.strip() != ""

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d,peliculas,cartelera):
    if codigo in peliculas:
        return False
    
    peliculas[codigo] = [titulo, genero, clasificacion,duracion,idioma,es_3d]
    cartelera[codigo] = [0, 1]
    return True

def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe Ingresar un valor entero.")
def leer_sn(mensaje):
    while True:
        es_3d = input(mensaje).lower()
        if validar_sn(es_3d):
            return es_3d
        print("Debe ingresar 's' o 'n'")


def gestionar_agregar_pelicula(peliculas,cartelera):
    codigo = input("Ingrese codigo de las peliculas: ")
    if not validar_codigo_nuevo(codigo, peliculas):
        print("El codigo no es valido o ya existe.")
        return
    
    titulo = input("Ingrese nombre de la pelicula: ")
    if not validar_titulo(titulo):
        print("El titulo no es válido.")
        return
    
    genero = input("Ingrese genero(drama, acción, documental, comedia, thriller, ciencia ficción): ")
    if not validar_genero(genero):
        print("El genero no es válido.")
        return
    clasificacion = input("Ingrese la clasificación (A, B o C): ")
    if not validar_clasificacion(clasificacion):
        print("La clasificación ingresada no es válida.")
        return
    
    es_3d = input("Ingrese si la pelicula es 3D o no (s/n): ")
    if not validar_sn(es_3d):
        print("La opción ingresada no es válida.")
        return
    
    idioma = input ("Ingrese el idioma de la pelicula: ")
    if not validar_idioma(idioma):
        print("El idioma no es válido.")
        return
    
    duracion = input("Ingrese duración (minutos): ")
    if not validar_duracion(duracion):
        print("La duración ingresada no es válida.")
        return
    
    acceso_pelicula_3d = leer_sn("Desea acceder a la pelicula 3D? (s/n): ")
    acceso_pelicula_3d = es_3d == "s"

    precio = leer_entero("Ingrese precio: ")
    if not validar_precio:
        print("El precio no es válido.")
        return
    
    cupos = leer_entero("Ingrese cupos disponibles: ")
    if not validar_cupos(cupos):
        print("Los cupos no son válidos.")
        return
    
    agregado = agregar_pelicula(codigo, titulo,genero,duracion,clasificacion,idioma,es_3d,peliculas,cartelera)
    if agregado:
        print("Pelicula Agregado")
    else:
        print("El codigo ya existe.")


#Opcion 5 -- Eliminar pelicula
def eliminar_pelicula(codigo,peliculas,cartelera):
    if buscar_codigo(codigo,peliculas):
        del peliculas[codigo]
        del cartelera[codigo]
        return False
    else:
        return True
    


def main():
    peliculas = {
        'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
        'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
        'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
        'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
        'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
        'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
    }

    cartelera = {
        'P101': [5990, 40],
        'P102': [7990, 0],
        'P103': [4990, 25],
        'P104': [6990, 12],
        'P105': [8990, 8],
        'P106': [7490, 3]
    }   
    opcion = 0
    while opcion != 6:
        
        print("======= Menú Principal ========")
        print("1. Cupos por género.")
        print("2. Búsqueda de películas por rango de precio")
        print("3. Actualizar precio de película.")
        print("4. Agregar película.")
        print("5. Eliminar película.")
        print("6. salir")
        
        
        
        if opcion == 1:
            genero = input("Ingrese el genero de la pelicula a consultar: ")
            cupos_genero(genero, peliculas, cartelera)

        elif opcion == 2:
            p_min, p_max = leer_rango_precios()
            busqueda_precio(p_min, p_max, peliculas, cartelera)

        elif opcion == 3:
            gestionar_actualizacion_precio(peliculas,cartelera)

        elif opcion == 4:
            gestionar_agregar_pelicula(peliculas, cartelera)

        elif opcion == 5:
            codigo = input("ingrese codigo de la pelicula: ")
            eliminado = eliminar_pelicula(codigo, peliculas, cartelera)

            if eliminado:
                print("Pelicula Eliminada.")
            else:
                print("El código no existe.")

        elif opcion == 6:
            print("Programa finalizado.")
            break
        else:
            print("Debe seleccionar una opción válida.")
        leer_opcion()
main()








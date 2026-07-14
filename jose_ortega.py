diccionnario_planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True,
    'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}
diccionario_inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],
}

def leer_opcion():
    print("==========MENU PRINCIPAL==========")
    print("1.cupos por tipo de plan")
    print("2.busqueda de planes por rango de precios")
    print("3.actualizar precio de plan")
    print("4.agregar plan")
    print("5.eliminar plan")
    print("6.salir")
    print("==================================")
    return leer_opcion

def opcion_elegida(op):
    try:
        op = int(input("ingrese una opcion entre (1-6): "))
    except ValueError:
        print("debe selecconar una opcion valida")
        return op 
    
def cupos_tipo (tipo, op):
        if op == 1:
         for i in diccionnario_planes:
            try:
                 tipo_plan = input("ingrese si el tipo de plan es (anual, trimestral,mensual)").lower()
                    
                 if tipo_plan == "mensual":
                    print(f"existen {diccionario_inscripciones['F001', 'F002','F006']} cupos disponibles")
                 elif tipo_plan == "trimestral":
                            print (f"existen {diccionario_inscripciones['F003','F004']} cupos disponibles")
                 elif tipo_plan == "anual":
                            print (f"existen  {diccionario_inscripciones['F005']}cupos disponibles")
            except ValueError:
                print("[error] porfavor ingrese una opcion valida")
def busqueda_precio(p_min, p_max):
     try:
            p_min = int(input("ingrese precio minimo"))> 0
            p_max = int(input("ingrese precio maximo "))> 0
            if p_min > p_max:
                print("[error] el precio minimo no puede ser mayor a precio maximo")
            elif p_max >= 159990:
                print(f"tiene disponible los planes: {diccionnario_planes['F001','F002','F003','F004','F005','F006']}")
            elif p_max <= 39990:
                print(f"tiene disponible los planes: {diccionnario_planes['F001','F002','F003','F004','F006']}")
            elif p_max <= 22990:
                print(f"tiene disponible los planes: {diccionnario_planes['F001','F002','F006']}")
            elif p_max <= 18990:
                print(f"tiene disponible los planes: {diccionnario_planes['F001','F006']}")
            elif p_max <= 14990:
                print(f"tiene disponible los planes: {diccionnario_planes['F001']}")
            else:
                print("[error]")
            
     except ValueError:
          print("[error] porfavor ingresar un numero")
          return busqueda_precio 
def buscar_codigo(codigo):
     try:
            for i in diccionario_inscripciones:
                codigo = input("que codigo busca? entre (f001-f006")
                nuevo_precio = int(input("ingrese nuevo precio: "))
                if codigo not in diccionario_inscripciones:
                    print("el codigo ingresado no existe ")
                actualizar_precio = input("desea actualizar precio(s/n):").lower()
                if actualizar_precio == "s":
                     continue
                elif actualizar_precio == "n":
                     return leer_opcion
     except ValueError:
          print("ingrese una opcion valida")

def actualizar_precio(codigo, nuevo_precio):
     buscar_codigo()
     if buscar_codigo == True:
          return
          

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases,horario, precio, cupos):
     try:
          codigo = input("ingrese codigo: ").strip() != " "
          nombre = input("ingrese nombre: ").strip() != " "
          tipo = input("ingrese tipo (mensual, trimestral,anual): ")
          duracion = int(input("ingrese duracion de (1-12meses): ")) > 0
          acceso_piscina = input("acceso a piscina (s/n?): ")
          incluye_clases = input("incluye clases? (s/n): ").strip() != " "
          horario = input("que horario ?(mañana,libre,noche): ").strip() != " "
          precio = int(input("ingrese precio: ")) > 0
          cupos = int(input("ingrese cupos"))
     except ValueError:
          print ("ingrese una opcion valida")

def eliminar_plan(codigo):
     buscar_codigo()
     if codigo == True:
        
        return


leer_opcion()
while opcion_elegida("op") != 6:
    opcion_elegida("op")

    if opcion_elegida("op") == 1:
        cupos_tipo()
    elif opcion_elegida("op") == 2:
        busqueda_precio()
    elif opcion_elegida("op") == 3:
        actualizar_precio()
    elif opcion_elegida("op") == 4:
        agregar_plan()
    elif opcion_elegida("op") == 5:
        eliminar_plan()
    elif opcion_elegida("op") == 6:
        print("programa finalizado")  
    else:
        print ("error")
        
     


     


          

     
         

                



    
    
    
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante: Laura Sofía Ospina López
# Problema 3: Control de inventario y reabastecimiento
# Programa: Ingeniería de Sistemas

# Constante
NOMBRE_NEGOCIO = "Las Delicias de Machita"


# Matriz de inventario
# Código, nombre del artículo, stock actual y stock mínimo

inventario = [
    # Carnes, proteínas y lácteos
    ["A001", "Carne de hamburguesa (und)", 60, 90],
    ["A002", "Chorizos (paquete)", 2, 3],
    ["A003", "Jamón (paquete)", 5, 4],
    ["A004", "Queso (bloques)", 1, 2],
    ["A005", "Huevos (und)", 4, 10],
    ["A006", "Tocineta (und)", 45, 40],
    ["A007", "Gallina entera (und)", 8, 6],
    ["A008", "Sobrebarriga (porciones)", 60, 40],
    ["A009", "Pollo pierna pernil (und)", 30, 20],

    # Panadería, granos y otros alimentos
    ["A010", "Pan de hamburguesa (und)", 12, 24],
    ["A011", "Pan de perro (und)", 16, 12],
    ["A012", "Arroz (lb)", 20, 15],
    ["A013", "Papa (arrobas)", 1, 1],
    ["A014", "Plátano (und)", 2, 5],
    ["A015", "Aceite (envases de 3 L)", 0, 1],
    ["A016", "Papa ripio (paquetes)", 4, 3],

    # Verduras e ingredientes
    ["A017", "Tomate (und)", 6, 12],
    ["A018", "Cebolla caramelizada (recipientes)", 0, 3],
    ["A019", "Cebolla larga (lb)", 0, 6],
    ["A020", "Cilantro (manojos)", 0, 1],
    ["A021", "Pimentón (und)", 4, 6],
    ["A022", "Lechuga (und)", 1, 2],
    ["A023", "Limón (envases de 2 L)", 1, 1],
    ["A024", "Cebolla cabezona (und)", 0, 10],

    # Bebidas
    ["A025", "Coca-Cola 400 ml (und)", 1, 48],
    ["A026", "Quatro 400 ml (und)", 3, 36],
    ["A027", "Hit 500 ml (und)", 0, 36],
    ["A028", "Café (paquetes)", 4, 3],
    ["A029", "Panela (und)", 15, 6],
    ["A030", "Aromáticas (manojo)", 1, 2],

    # Salsas
    ["A031", "Salsa de tomate (1 kg)", 1, 1],
    ["A032", "Salsa tártara (1 kg)", 1, 1],
    ["A033", "Salsa rosada (1 kg)", 1, 1],
    ["A034", "Salsa de ajo (1 kg)", 1, 1],
    ["A035", "Salsa BBQ (1 kg)", 1, 1],
    ["A036", "Salsa de piña (1 kg)", 1, 1],
    ["A037", "Salsa de maíz (1 kg)", 0, 1],

    # Desechables y empaques
    ["A038", "Platos (paquetes)", 10, 6],
    ["A039", "Servilletas (paquete)", 10, 6],
    ["A040", "Vasos (paquetes)", 4, 6],
    ["A041", "Bolsas de basura (und)", 25, 10],
    ["A042", "J1 (und)", 20, 15],
    ["A043", "Bolsas de 3 kg (und)", 50, 50],
    ["A044", "Bolsas de 5 kg (und)", 60, 50],
    ["A045", "Papel aluminio (rollos)", 1, 2],
    ["A046", "Vinipel (rollos)", 1, 2],
    ["A047", "Cajas de hamburguesa (und)", 4, 100],
    ["A048", "Cajas de perro (und)", 50, 100],

    # Aseo y funcionamiento del negocio
    ["A049", "Jabón Rey (und)", 0, 4],
    ["A050", "Cloro (envases)", 2, 4],
    ["A051", "Vinagre (envases)", 1, 2],
    ["A052", "Gas (cilindros)", 3, 5]
]


# Función para calcular la cantidad a solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Función para actualizar el stock actual
def actualizar_stock():
    codigo = input("Ingrese el código del artículo: ").upper().strip()

    for articulo in inventario:
        if articulo[0] == codigo:
            print(f"Artículo: {articulo[1]}")
            print(f"Stock actual: {articulo[2]}")
            print(f"Stock mínimo: {articulo[3]}")

            try:
                nuevo_stock = int(input("Ingrese el nuevo stock actual: "))

                if nuevo_stock >= 0:
                    articulo[2] = nuevo_stock
                    print("Stock actualizado correctamente.")
                else:
                    print("Error: el stock no puede ser negativo.")

            except ValueError:
                print("Error: debe ingresar un número entero.")

            return

    print("Error: el código del artículo no existe.")


# Función para consultar el inventario actual
def consultar_inventario():
    print(f"\nINVENTARIO - {NOMBRE_NEGOCIO}")
    print("-" * 85)
    print(f"{'Código':<8}{'Artículo':<45}{'Stock actual':>15}{'Stock mínimo':>15}")
    print("-" * 85)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        print(f"{codigo:<8}{nombre:<45}{stock_actual:>15}{stock_minimo:>15}")

    print("-" * 85)


# Función para generar el informe de reabastecimiento
def generar_informe():
    print(f"\nINFORME DE REABASTECIMIENTO - {NOMBRE_NEGOCIO}")
    print("-" * 85)
    print(f"{'Código':<8}{'Artículo':<45}{'Cantidad a pedir':>20}")
    print("-" * 85)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_reabastecimiento(stock_actual, stock_minimo)

        print(f"{codigo:<8}{nombre:<45}{cantidad_pedir:>20}")

    print("-" * 85)


# Menú principal del programa
def menu_principal():
    while True:
        print(f"\n{NOMBRE_NEGOCIO.upper()}")
        print("Sistema de control de inventario")
        print("-" * 45)
        print("1. Actualizar stock de un artículo")
        print("2. Consultar inventario actual")
        print("3. Generar informe de reabastecimiento")
        print("4. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            actualizar_stock()

        elif opcion == "2":
            consultar_inventario()

        elif opcion == "3":
            generar_informe()

        elif opcion == "4":
            print("Gracias por utilizar el sistema de inventario.")
            break

        else:
            print("Error: seleccione una opción del 1 al 4.")


# Inicio de la ejecución del programa
menu_principal()

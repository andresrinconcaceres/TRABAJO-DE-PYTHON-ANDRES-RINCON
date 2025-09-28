clientes = []

def crear_cliente():
    id_cliente = input("Ingrese ID del cliente: ")
    nombre = input("Ingrese nombre del cliente: ")
    correo = input("Ingrese correo del cliente: ")
    telefono = input("Ingrese teléfono del cliente: ")
    cliente = (id_cliente, nombre, correo, telefono, [])
    clientes.append(cliente)
    print("Cliente agregado exitosamente.")

def listar_clientes():
    if not clientes:
        print("No hay clientes registrados.")
        return
    for cliente in clientes:
        print(f"ID: {cliente[0]} | Nombre: {cliente[1]} | Correo: {cliente[2]} | Tel: {cliente[3]}")
        if cliente[4]:
            for factura in cliente[4]:
                print(f"   Factura -> Código: {factura[0]}, Fecha: {factura[1]}, Monto: {factura[2]}, Ítems: {factura[3]}")

def buscar_cliente():
    id_cliente = input("Ingrese el ID del cliente a buscar: ")
    for cliente in clientes:
        if cliente[0] == id_cliente:
            print(f"ID: {cliente[0]} | Nombre: {cliente[1]} | Correo: {cliente[2]} | Tel: {cliente[3]}")
            return cliente
    print("Cliente no encontrado.")
    return None

def actualizar_cliente():
    cliente = buscar_cliente()
    if cliente:
        nombre = input("Nuevo nombre: ")
        correo = input("Nuevo correo: ")
        telefono = input("Nuevo teléfono: ")
        facturas = cliente[4]
        clientes.remove(cliente)
        clientes.append((cliente[0], nombre, correo, telefono, facturas))
        print("Cliente actualizado.")

def eliminar_cliente():
    cliente = buscar_cliente()
    if cliente:
        clientes.remove(cliente)
        print("Cliente eliminado.")

def crear_factura(cliente):
    codigo = input("Ingrese código de factura: ")
    fecha = input("Ingrese fecha de factura: ")
    monto = float(input("Ingrese monto total: "))
    items = int(input("Ingrese cantidad de ítems: "))
    factura = (codigo, fecha, monto, items)
    cliente[4].append(factura)
    print("Factura agregada exitosamente.")

def listar_facturas(cliente):
    if not cliente[4]:
        print("No hay facturas registradas para este cliente.")
        return
    for factura in cliente[4]:
        print(f"Código: {factura[0]} | Fecha: {factura[1]} | Monto: {factura[2]} | Ítems: {factura[3]}")

def actualizar_factura(cliente):
    codigo = input("Ingrese el código de factura a actualizar: ")
    for factura in cliente[4]:
        if factura[0] == codigo:
            fecha = input("Nueva fecha: ")
            monto = float(input("Nuevo monto: "))
            items = int(input("Nueva cantidad de ítems: "))
            cliente[4].remove(factura)
            cliente[4].append((codigo, fecha, monto, items))
            print("Factura actualizada.")
            return
    print("Factura no encontrada.")

def eliminar_factura(cliente):
    codigo = input("Ingrese el código de factura a eliminar: ")
    for factura in cliente[4]:
        if factura[0] == codigo:
            cliente[4].remove(factura)
            print("Factura eliminada.")
            return
    print("Factura no encontrada.")

def submenu_facturas(cliente):
    while True:
        print("\n--- SUBMENÚ FACTURAS ---")
        print("1. Crear factura")
        print("2. Listar facturas")
        print("3. Actualizar factura")
        print("4. Eliminar factura")
        print("5. Volver al menú principal")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            crear_factura(cliente)
        elif opcion == "2":
            listar_facturas(cliente)
        elif opcion == "3":
            actualizar_factura(cliente)
        elif opcion == "4":
            eliminar_factura(cliente)
        elif opcion == "5":
            break
        else:
            print("Opción inválida.")

def menu_principal():
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Crear cliente")
        print("2. Listar clientes")
        print("3. Buscar cliente")
        print("4. Actualizar cliente")
        print("5. Eliminar cliente")
        print("6. Submenú facturas")
        print("7. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            crear_cliente()
        elif opcion == "2":
            listar_clientes()
        elif opcion == "3":
            buscar_cliente()
        elif opcion == "4":
            actualizar_cliente()
        elif opcion == "5":
            eliminar_cliente()
        elif opcion == "6":
            cliente = buscar_cliente()
            if cliente:
                submenu_facturas(cliente)
        elif opcion == "7":
            break
        else:
            print("Opción inválida.")

menu_principal()

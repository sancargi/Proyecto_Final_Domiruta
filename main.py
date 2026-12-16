from typing import Optional

from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.pedido import Pedido
from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos
from util.recursion import sumar_valores, contar_urgentes


def buscar_pedido(pedidos: ListaEnlazada[Pedido], id_pedido: int) -> Optional[Pedido]:
    """Devuelve el pedido con ese número, o None si no existe."""
    actual = pedidos._cabeza  # recorremos los nodos uno por uno
    while actual is not None:
        if actual._dato.id == id_pedido:
            return actual._dato
        actual = actual._siguiente
    return None


def registrar_cliente(directorio: DirectorioClientes) -> None:
    """Pide los datos y registra un cliente nuevo."""
    codigo = int(input("Código: "))
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    barrio = input("Barrio: ")
    # registrar devuelve False si el código ya existe
    if directorio.registrar(Cliente(codigo, nombre, telefono, barrio)):
        print("Cliente registrado.")
    else:
        print("Ya existe un cliente con ese código.")

def buscar_cliente(directorio: DirectorioClientes) -> None:
    """Busca un cliente por código y lo muestra."""
    codigo = int(input("Código: "))
    cliente = directorio.buscar(codigo)  # usa la tabla hash
    if cliente is None:
        print("No existe un cliente con ese código.")
    else:
        print(cliente)


def crear_pedido(directorio: DirectorioClientes, gestor: GestorPedidos,
                 pedidos: ListaEnlazada[Pedido], id_pedido: int) -> bool:
    """Crea un pedido. Devuelve True si se creó."""
    codigo = int(input("Código del cliente: "))
    cliente = directorio.buscar(codigo)
    if cliente is None:
        print("No existe un cliente con ese código.")
        return False
    descripcion = input("Descripción: ")
    valor = float(input("Valor: "))
    barrio_destino = input("Barrio de destino: ")
    urgente = input("¿Es urgente? (s/n): ").lower() == "s"
    pedido = Pedido(id_pedido, codigo, descripcion, valor, barrio_destino, urgente)
    gestor.crear_pedido(pedido)        # entra a la cola de prioridad
    cliente.agregar_pedido(pedido)     # se guarda en el historial del cliente
    pedidos.insertar_final(pedido)     # lista para encontrarlo luego por su número
    print(f"Pedido {id_pedido} creado.")
    return True

def asignar_siguiente(gestor: GestorPedidos) -> None:
    """Asigna el siguiente pedido de la cola."""
    pedido = gestor.asignar_siguiente()
    if pedido is None:
        print("No hay pedidos en espera.")
    else:
        print("Pedido asignado:", pedido)


def cancelar_pedido(gestor: GestorPedidos, pedidos: ListaEnlazada[Pedido]) -> None:
    """Cancela un pedido según su número."""
    id_pedido = int(input("Número del pedido: "))
    pedido = buscar_pedido(pedidos, id_pedido)
    if pedido is None:
        print("No existe un pedido con ese número.")
    elif gestor.cancelar_pedido(pedido):
        print("Pedido cancelado.")
    else:
        print("Ese pedido no se puede cancelar.")


def deshacer(gestor: GestorPedidos) -> None:
    """Deshace la última operación."""
    if gestor.deshacer():
        print("Operación deshecha.")
    else:
        print("No hay operaciones para deshacer.")


def ver_historial(directorio: DirectorioClientes) -> None:
    """Muestra el historial de un cliente, su total y sus pedidos urgentes."""
    codigo = int(input("Código del cliente: "))
    cliente = directorio.buscar(codigo)
    if cliente is None:
        print("No existe un cliente con ese código.")
        return
    historial = cliente.historial()
    print(f"Historial de {cliente.nombre}:")
    print(historial)
    # Las funciones recursivas reciben el primer nodo de la lista
    print("Total:", sumar_valores(historial._cabeza))
    print("Urgentes:", contar_urgentes(historial._cabeza))

def reporte_ordenados(directorio: DirectorioClientes) -> None:
    """Muestra todos los clientes ordenados por código."""
    if len(directorio) == 0: 
        print("No hay clientes registrados.")
        return
    directorio.clientes_ordenados(print)  # print se ejecuta con cada cliente


def reporte_rango(directorio: DirectorioClientes) -> None:
    """Muestra los clientes con código entre dos valores."""
    bajo = int(input("Código inicial: "))
    alto = int(input("Código final: "))
    print("Clientes en el rango:")  
    directorio.clientes_en_rango(bajo, alto, print) 

def main() -> None:
    """Menú principal."""
    directorio = DirectorioClientes()
    gestor = GestorPedidos()
    pedidos: ListaEnlazada[Pedido] = ListaEnlazada()
    siguiente_id = 1  # número del próximo pedido
    opcion = ""
    while opcion != "0":
        print("\n--- DomiRuta ---")
        print("1. Registrar cliente")
        print("2. Buscar cliente por código")
        print("3. Crear pedido")
        print("4. Asignar siguiente pedido")
        print("5. Cancelar pedido")
        print("6. Ver cola de espera")
        print("7. Deshacer")
        print("8. Ver historial de un cliente")
        print("9. Reporte de clientes ordenados")
        print("10. Reporte de clientes por rango de códigos")
        print("0. Salir")
        opcion = input("Opción: ")
        try:
            if opcion == "1":
                registrar_cliente(directorio)
            elif opcion == "2":
                buscar_cliente(directorio)
            elif opcion == "3":
                if crear_pedido(directorio, gestor, pedidos, siguiente_id):
                    siguiente_id += 1  # solo avanza si el pedido sí se creó
            elif opcion == "4":
                asignar_siguiente(gestor)
            elif opcion == "5":
                cancelar_pedido(gestor, pedidos)
            elif opcion == "6":
                print(gestor.ver_cola())
            elif opcion == "7":
                deshacer(gestor)
            elif opcion == "8":
                ver_historial(directorio)
            elif opcion == "9":
                reporte_ordenados(directorio)
            elif opcion == "10":
                reporte_rango(directorio)    
            elif opcion != "0":
                print("Opción inválida.")
        except ValueError:  # pasa si escriben letras donde va un número
            print("Dato inválido, intenta de nuevo.")


# Esto hace que main() se ejecute solo al correr "python main.py"
if __name__ == "__main__":
    main()
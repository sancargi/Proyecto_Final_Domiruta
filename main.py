from typing import Optional

from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.pedido import Pedido
from util.recursion import sumar_valores, contar_urgentes


def buscar_cliente(clientes: ListaEnlazada[Cliente], codigo: int) -> Optional[Cliente]:
    """Devuelve el cliente con ese código, o None si no existe."""
    # Cliente compara solo por código, así que buscamos con uno "vacío"
    posicion = clientes.buscar(Cliente(codigo, "", "", ""))
    if posicion == -1:
        return None
    return clientes.obtener(posicion)


def registrar_cliente(clientes: ListaEnlazada[Cliente]) -> None:
    """Pide los datos y registra un cliente nuevo."""
    codigo = int(input("Código: "))
    if buscar_cliente(clientes, codigo) is not None:  # evita códigos repetidos
        print("Ya existe un cliente con ese código.")
        return
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    barrio = input("Barrio: ")
    clientes.insertar_final(Cliente(codigo, nombre, telefono, barrio))
    print("Cliente registrado.")


def crear_pedido(clientes: ListaEnlazada[Cliente], id_pedido: int) -> bool:
    """Crea un pedido y lo agrega al historial del cliente. True si se creó."""
    codigo = int(input("Código del cliente: "))
    cliente = buscar_cliente(clientes, codigo)
    if cliente is None:
        print("No existe un cliente con ese código.")
        return False
    descripcion = input("Descripción: ")
    valor = float(input("Valor: "))
    barrio_destino = input("Barrio de destino: ")
    urgente = input("¿Es urgente? (s/n): ").lower() == "s"
    pedido = Pedido(id_pedido, codigo, descripcion, valor, barrio_destino, urgente)
    cliente.agregar_pedido(pedido)  # va al historial del cliente
    print(f"Pedido {id_pedido} creado.")
    return True


def ver_historial(clientes: ListaEnlazada[Cliente]) -> None:
    """Muestra el historial de un cliente, su total y sus pedidos urgentes."""
    codigo = int(input("Código del cliente: "))
    cliente = buscar_cliente(clientes, codigo)
    if cliente is None:
        print("No existe un cliente con ese código.")
        return
    historial = cliente.historial()
    print(f"Historial de {cliente.nombre}:")
    print(historial)  # usa el __str__ de la lista
    # Las funciones recursivas reciben el primer nodo de la lista
    print("Total:", sumar_valores(historial._cabeza))
    print("Urgentes:", contar_urgentes(historial._cabeza))


def main() -> None:
    """Menú principal."""
    clientes: ListaEnlazada[Cliente] = ListaEnlazada()
    siguiente_id = 1  # número del próximo pedido
    opcion = ""
    while opcion != "0":
        print("\n--- DomiRuta ---")
        print("1. Registrar cliente")
        print("2. Crear pedido")
        print("3. Ver historial de un cliente")
        print("0. Salir")
        opcion = input("Opción: ")
        try:
            if opcion == "1":
                registrar_cliente(clientes)
            elif opcion == "2":
                if crear_pedido(clientes, siguiente_id):
                    siguiente_id += 1  # solo avanza si el pedido sí se creó
            elif opcion == "3":
                ver_historial(clientes)
            elif opcion != "0":
                print("Opción inválida.")
        except ValueError:  # pasa si escriben letras donde va un número
            print("Dato inválido, intenta de nuevo.")


# Esto hace que main() se ejecute solo al correr "python main.py"
if __name__ == "__main__":
    main()
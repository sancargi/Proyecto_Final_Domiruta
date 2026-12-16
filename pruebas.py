from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.pedido import Pedido, EstadoPedido
from servicios.gestor_pedidos import GestorPedidos
from util.recursion import invertir_lista

# Cada caso devuelve True si pasa y False si falla


def caso_1() -> bool:
    """Eliminar de una lista vacía devuelve False sin lanzar error."""
    lista: ListaEnlazada[int] = ListaEnlazada()
    try:
        return lista.eliminar(5) is False
    except Exception:
        return False  # si lanzó un error, la prueba falla


def caso_2() -> bool:
    """Invertir 1 -> 2 -> 3 -> 4 da 4 -> 3 -> 2 -> 1."""
    lista: ListaEnlazada[int] = ListaEnlazada()
    for numero in range(1, 5):
        lista.insertar_final(numero)
    nodo = invertir_lista(lista._cabeza)
    esperado = 4
    while nodo is not None:  # debe ir saliendo 4, 3, 2, 1
        if nodo._dato != esperado:
            return False
        esperado -= 1
        nodo = nodo._siguiente
    return esperado == 0  # llegó hasta el 1


def caso_3() -> bool:
    """Crear pedido, cancelarlo y deshacer lo deja EN_ESPERA."""
    gestor = GestorPedidos()
    pedido = Pedido(1, 1, "Pizza", 20000.0, "Centro", False)
    gestor.crear_pedido(pedido)
    gestor.cancelar_pedido(pedido)
    gestor.deshacer()
    return pedido.estado == EstadoPedido.EN_ESPERA


def caso_4() -> bool:
    """Encolar A, B(urgente), C, D(urgente) y desencolar da B, D, A, C."""
    cola: ColaPrioridad[str] = ColaPrioridad()
    cola.encolar("A", False)
    cola.encolar("B", True)
    cola.encolar("C", False)
    cola.encolar("D", True)
    return (cola.desencolar() == "B" and cola.desencolar() == "D"
            and cola.desencolar() == "A" and cola.desencolar() == "C")


def caso_5() -> bool:
    """Los códigos 3, 14 y 25 (capacidad 11) quedan en la posición 3."""
    tabla: TablaHash[str] = TablaHash()
    tabla.insertar(3, "A")
    tabla.insertar(14, "B")
    tabla.insertar(25, "C")
    cubeta = tabla._tabla[3]  # la posición 3 debe tener los tres
    return (tabla._capacidad == 11 and cubeta is not None and len(cubeta) == 3
            and tabla.buscar(3) == "A" and tabla.buscar(14) == "B"
            and tabla.buscar(25) == "C")


def caso_6() -> bool:
    """Con 12 elementos la tabla se redimensiona y conserva todo."""
    tabla: TablaHash[int] = TablaHash()
    for numero in range(1, 13):
        tabla.insertar(numero, numero * 10)
    if tabla._capacidad <= 11 or len(tabla) != 12:  # debe haber crecido
        return False
    for numero in range(1, 13):  # y no se debe haber perdido ningún dato
        if tabla.buscar(numero) != numero * 10:
            return False
    return True


def mostrar(numero: int, descripcion: str, paso: bool) -> int:
    """Imprime el resultado de un caso y devuelve 1 si pasó, 0 si falló."""
    if paso:
        print(f"Caso {numero}: PASA  - {descripcion}")
        return 1
    print(f"Caso {numero}: FALLA - {descripcion}")
    return 0


def main() -> None:
    """Ejecuta todos los casos y muestra cuántos pasaron."""
    pasaron = 0
    pasaron += mostrar(1, "Eliminar de una lista vacía", caso_1())
    pasaron += mostrar(2, "Invertir la lista 1, 2, 3, 4", caso_2())
    pasaron += mostrar(3, "Crear pedido, cancelarlo y deshacer", caso_3())
    pasaron += mostrar(4, "Cola de prioridad: B, D, A, C", caso_4())
    pasaron += mostrar(5, "Hash: 3, 14 y 25 en la posición 3", caso_5())
    pasaron += mostrar(6, "Hash: redimensiona con 12 elementos", caso_6())
    print(f"\n{pasaron} de 6 pruebas pasaron.")


if __name__ == "__main__":
    main()
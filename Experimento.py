import random
import time

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente

TOTAL_CLIENTES = 10000
TOTAL_BUSQUEDAS = 1000


def main() -> None:
    """Compara 1000 búsquedas en la lista enlazada y en la tabla hash."""
    random.seed(42)  # misma semilla = mismos códigos en cada ejecución
    lista: ListaEnlazada[Cliente] = ListaEnlazada()
    tabla: TablaHash[Cliente] = TablaHash()
    buscados: ListaEnlazada[Cliente] = ListaEnlazada()  # clientes que vamos a buscar

    # Creamos 10 000 clientes con código aleatorio y sin repetir
    creados = 0
    while creados < TOTAL_CLIENTES:
        codigo = random.randint(1, 1000000)
        if tabla.buscar(codigo) is not None:  # código repetido: lo saltamos
            continue
        cliente = Cliente(codigo, f"Cliente {creados}", "300", "Centro")
        lista.insertar_final(cliente)
        tabla.insertar(codigo, cliente)
        if creados % 10 == 0:  # 1 de cada 10: son 1000, repartidos por toda la lista
            buscados.insertar_final(cliente)
        creados += 1

    # Búsquedas en la lista enlazada (recorre nodo por nodo)
    inicio = time.perf_counter()
    encontrados_lista = 0
    actual = buscados._cabeza
    while actual is not None:
        if lista.buscar(actual._dato) != -1:
            encontrados_lista += 1
        actual = actual._siguiente
    tiempo_lista = time.perf_counter() - inicio

    # Búsquedas en la tabla hash (va directo a la posición)
    inicio = time.perf_counter()
    encontrados_hash = 0
    actual = buscados._cabeza
    while actual is not None:
        if tabla.buscar(actual._dato.codigo) is not None:
            encontrados_hash += 1
        actual = actual._siguiente
    tiempo_hash = time.perf_counter() - inicio

    print(f"Clientes cargados: {len(lista)}")
    print(f"Capacidad final de la tabla hash: {tabla._capacidad}")
    print(f"Lista enlazada: {tiempo_lista:.4f} s ({encontrados_lista} encontrados)")
    print(f"Tabla hash:     {tiempo_hash:.4f} s ({encontrados_hash} encontrados)")
    print(f"La tabla hash fue {tiempo_lista / tiempo_hash:.0f} veces más rápida")


if __name__ == "__main__":
    main()
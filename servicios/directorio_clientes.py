from typing import Callable, Optional  # CAMBIO: se agrega Callable y se quita el import de ListaEnlazada

from estructuras.arbol_bst import ArbolBST
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


class DirectorioClientes:
    """Administra los clientes con una tabla hash y un árbol binario de búsqueda."""

    def __init__(self) -> None:
        """Crea el directorio de clientes."""
        self._clientes: TablaHash[Cliente] = TablaHash()
        self._arbol: ArbolBST[Cliente] = ArbolBST()  # para los reportes ordenados

    def registrar(self, cliente: Cliente) -> bool:
        """Registra un cliente si su código no existe."""
        # O(1) promedio; O(n) en el peor caso.
        if self._clientes.buscar(cliente.codigo) is not None:
            return False

        self._clientes.insertar(cliente.codigo, cliente)
        self._arbol.insertar(cliente)  # también se guarda en el árbol
        return True

    def buscar(self, codigo: int) -> Optional[Cliente]:
        """Busca un cliente por su código."""
        # O(1) promedio; O(n) en el peor caso.
        return self._clientes.buscar(codigo)

    def eliminar(self, codigo: int) -> bool:
        """Elimina un cliente según su código."""
        # O(1) promedio; O(n) en el peor caso.
        cliente = self._clientes.buscar(codigo)  # necesitamos el cliente para sacarlo del árbol
        if cliente is None:
            return False
        self._arbol.eliminar(cliente)
        return self._clientes.eliminar(codigo)

    # CAMBIO: ahora recibe una función "visitar" y no devuelve una lista
    def clientes_ordenados(self, visitar: Callable[[Cliente], None]) -> None:
        """Visita todos los clientes ordenados por código."""
        self._arbol.inorden(visitar)  # CAMBIO: el árbol llama a visitar con cada cliente

    # CAMBIO: ahora recibe una función "visitar" y no devuelve una lista
    def clientes_en_rango(self, bajo: int, alto: int,
                          visitar: Callable[[Cliente], None]) -> None:
        """Visita los clientes con código entre bajo y alto, sin recorrer todo el árbol."""
        # Cliente compara solo por código: usamos clientes "vacíos" como límites
        self._arbol.en_rango(Cliente(bajo, "", "", ""),  # CAMBIO: el método se llama en_rango
                             Cliente(alto, "", "", ""), visitar)

    def __len__(self) -> int:
        """Devuelve la cantidad de clientes registrados."""
        # O(1): consulta el tamaño de la tabla hash.
        return len(self._clientes)
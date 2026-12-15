from typing import Optional

from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


class DirectorioClientes:
    """Administra los clientes utilizando una tabla hash."""

    def __init__(self) -> None:
        """Crea el directorio de clientes."""
        self._clientes: TablaHash[Cliente] = TablaHash()

    def registrar(self, cliente: Cliente) -> bool:
        """Registra un cliente si su código no existe."""
        # O(1) promedio; O(n) en el peor caso.
        if self._clientes.buscar(cliente.codigo) is not None:
            return False

        self._clientes.insertar(cliente.codigo, cliente)
        return True

    def buscar(self, codigo: int) -> Optional[Cliente]:
        """Busca un cliente por su código."""
        # O(1) promedio; O(n) en el peor caso.
        return self._clientes.buscar(codigo)

    def eliminar(self, codigo: int) -> bool:
        """Elimina un cliente según su código."""
        # O(1) promedio; O(n) en el peor caso.
        return self._clientes.eliminar(codigo)

    def __len__(self) -> int:
        """Devuelve la cantidad de clientes registrados."""
        # O(1): consulta el tamaño de la tabla hash.
        return len(self._clientes)

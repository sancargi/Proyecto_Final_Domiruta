from estructuras.lista_enlazada import ListaEnlazada  # para el historial
from modelo.pedido import Pedido                       # para anotar el tipo


class Cliente:
    """Cliente de DomiRuta. Se compara solo por su código."""

    def __init__(self, codigo: int, nombre: str, telefono: str, barrio: str) -> None:
        """Crea un cliente con su historial de pedidos vacío."""
        self.codigo = codigo  # llave para buscar y ordenar
        self.nombre = nombre
        self.telefono = telefono
        self.barrio = barrio
        # lista donde se guardan los pedidos de este cliente
        self._historial: ListaEnlazada[Pedido] = ListaEnlazada()

    def agregar_pedido(self, pedido: Pedido) -> None:
        """NUEVO: agrega un pedido al historial del cliente."""
        self._historial.insertar_final(pedido)  # el más reciente queda al final

    def historial(self) -> ListaEnlazada[Pedido]:
        """NUEVO: devuelve la lista con los pedidos del cliente."""
        return self._historial

    def __lt__(self, otro: "Cliente") -> bool:
        """Permite cliente1 < cliente2 (compara códigos)."""
        return self.codigo < otro.codigo

    def __eq__(self, otro: object) -> bool:
        """Permite cliente1 == cliente2 (mismo código)."""
        return isinstance(otro, Cliente) and self.codigo == otro.codigo

    def __str__(self) -> str:
        """Texto para imprimir el cliente."""
        return f"{self.codigo} - {self.nombre} ({self.barrio})"
from typing import Generic, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class Pila(Generic[T]):
    """Pila (LIFO): el último que entra es el primero que sale."""

    def __init__(self) -> None:
        """Crea una pila vacía."""
        self._cima: Optional[Nodo[T]] = None  # el nodo de arriba
        self._tamano: int = 0

    def apilar(self, dato: T) -> None:
        """Pone un dato arriba de la pila."""
        nuevo = Nodo(dato)
        nuevo._siguiente = self._cima  # el nuevo apunta a la antigua cima
        self._cima = nuevo             # ahora el nuevo es la cima
        self._tamano += 1

    def desapilar(self) -> T:
        """Quita y devuelve el dato de arriba."""
        if self._cima is None:
            raise IndexError("La pila está vacía")
        dato = self._cima._dato
        self._cima = self._cima._siguiente  # la cima baja al siguiente
        self._tamano -= 1
        return dato

    def cima(self) -> T:
        """Devuelve el dato de arriba sin quitarlo."""
        if self._cima is None:
            raise IndexError("La pila está vacía")
        return self._cima._dato

    def esta_vacia(self) -> bool:
        """Dice si la pila no tiene elementos."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Permite usar len(pila)."""
        return self._tamano
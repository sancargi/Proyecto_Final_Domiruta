from typing import Generic, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class Cola(Generic[T]):
    """Cola (FIFO): el primero que entra es el primero que sale."""

    def __init__(self) -> None:
        """Crea una cola vacía."""
        self._frente: Optional[Nodo[T]] = None  # el primero en salir
        self._final: Optional[Nodo[T]] = None   # el último en llegar
        self._tamano: int = 0

    def encolar(self, dato: T) -> None:
        """Agrega un dato al final de la cola."""
        nuevo = Nodo(dato)
        if self._final is None:            # cola vacía
            self._frente = nuevo
        else:
            self._final._siguiente = nuevo  # el último apunta al nuevo
        self._final = nuevo
        self._tamano += 1

    def desencolar(self) -> T:
        """Quita y devuelve el dato del frente."""
        if self._frente is None:
            raise IndexError("La cola está vacía")
        dato = self._frente._dato
        self._frente = self._frente._siguiente  # el frente avanza
        if self._frente is None:                # si quedó vacía...
            self._final = None                  # ...tampoco hay final
        self._tamano -= 1
        return dato

    def frente(self) -> T:
        """Devuelve el dato del frente sin quitarlo."""
        if self._frente is None:
            raise IndexError("La cola está vacía")
        return self._frente._dato

    def esta_vacia(self) -> bool:
        """Dice si la cola no tiene elementos."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Permite usar len(cola)."""
        return self._tamano
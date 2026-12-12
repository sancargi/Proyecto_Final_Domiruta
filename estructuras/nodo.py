from typing import Generic, Optional, TypeVar

T = TypeVar("T")  # comodín: cualquier tipo de dato


class Nodo(Generic[T]):
    """Nodo de una estructura enlazada simple."""

    def __init__(self, dato: T) -> None:
        """Crea un nodo con un dato y sin siguiente."""
        self._dato: T = dato
        self._siguiente: Optional["Nodo[T]"] = None  # None = no apunta a nadie
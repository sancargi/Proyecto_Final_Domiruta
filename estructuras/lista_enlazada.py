from typing import Generic, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class ListaEnlazada(Generic[T]):
    """Lista enlazada simple construida con nodos."""

    def __init__(self) -> None:
        """Crea una lista vacía."""
        self._cabeza: Optional[Nodo[T]] = None  # primer nodo
        self._cola: Optional[Nodo[T]] = None    # último nodo (para insertar al final rápido)
        self._tamano: int = 0

    def insertar_inicio(self, dato: T) -> None:
        """Agrega un dato al inicio de la lista."""
        nuevo = Nodo(dato)
        nuevo._siguiente = self._cabeza  # el nuevo apunta a la antigua cabeza
        self._cabeza = nuevo
        if self._cola is None:           # lista vacía: también es el último
            self._cola = nuevo
        self._tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Agrega un dato al final de la lista."""
        nuevo = Nodo(dato)
        if self._cabeza is None:         # lista vacía
            self._cabeza = nuevo
            self._cola = nuevo
        else:
            self._cola._siguiente = nuevo  # el último apunta al nuevo
            self._cola = nuevo
        self._tamano += 1

    def insertar_en(self, pos: int, dato: T) -> None:
        """Inserta un dato en la posición pos (0 es el inicio)."""
        if pos < 0 or pos > self._tamano:
            raise IndexError("Posición inválida")
        if pos == 0:
            self.insertar_inicio(dato)
        elif pos == self._tamano:
            self.insertar_final(dato)
        else:
            anterior = self._cabeza
            for _ in range(pos - 1):     # llegamos al nodo anterior a pos
                anterior = anterior._siguiente
            nuevo = Nodo(dato)
            nuevo._siguiente = anterior._siguiente
            anterior._siguiente = nuevo
            self._tamano += 1

    def eliminar(self, dato: T) -> bool:
        """Elimina la primera coincidencia. Devuelve True si la eliminó."""
        if self._cabeza is None:         # lista vacía
            return False
        if self._cabeza._dato == dato:   # está en la cabeza
            self._cabeza = self._cabeza._siguiente
            if self._cabeza is None:     # quedó vacía
                self._cola = None
            self._tamano -= 1
            return True
        actual = self._cabeza
        while actual._siguiente is not None:
            if actual._siguiente._dato == dato:
                borrado = actual._siguiente
                actual._siguiente = borrado._siguiente  # saltamos el nodo borrado
                if borrado is self._cola:  # si era el último, actualizamos la cola
                    self._cola = actual
                self._tamano -= 1
                return True
            actual = actual._siguiente
        return False

    def buscar(self, dato: T) -> int:
        """Devuelve la posición del dato, o -1 si no está."""
        actual = self._cabeza
        posicion = 0
        while actual is not None:
            if actual._dato == dato:
                return posicion
            actual = actual._siguiente
            posicion += 1
        return -1

    def obtener(self, pos: int) -> T:
        """Devuelve el dato en la posición pos."""
        if pos < 0 or pos >= self._tamano:
            raise IndexError("Posición inválida")
        actual = self._cabeza
        for _ in range(pos):
            actual = actual._siguiente
        return actual._dato

    def esta_vacia(self) -> bool:
        """Dice si la lista no tiene elementos."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Permite usar len(lista)."""
        return self._tamano

    def __str__(self) -> str:
        """Permite usar print(lista). Ejemplo: 1 -> 2 -> 3"""
        if self._cabeza is None:
            return "(lista vacía)"
        texto = ""
        actual = self._cabeza
        while actual is not None:
            texto += str(actual._dato)
            if actual._siguiente is not None:
                texto += " -> "
            actual = actual._siguiente
        return texto
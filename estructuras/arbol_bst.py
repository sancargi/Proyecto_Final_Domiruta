from typing import Callable, Generic, Optional, TypeVar

from estructuras.cola import Cola

T = TypeVar("T")


class NodoArbol(Generic[T]):
    """Nodo de un árbol binario: guarda un dato y dos hijos."""

    def __init__(self, dato: T) -> None:
        """Crea un nodo sin hijos."""
        self._dato: T = dato
        self._izquierdo: Optional["NodoArbol[T]"] = None
        self._derecho: Optional["NodoArbol[T]"] = None


class ArbolBST(Generic[T]):
    """Árbol binario de búsqueda. Los datos deben poder compararse con <."""

    def __init__(self) -> None:
        """Crea un árbol vacío."""
        self._raiz: Optional[NodoArbol[T]] = None
        self._tamano: int = 0
        self._elimino: bool = False  # la usa eliminar()

    def insertar(self, dato: T) -> bool:
        """Inserta un dato. Devuelve False si ya existía."""
        # O(h): h es la altura (O(log n) balanceado, O(n) si no).
        nuevo = NodoArbol(dato)
        if self._raiz is None:
            self._raiz = nuevo
            self._tamano = 1
            return True
        actual = self._raiz
        while True:
            if dato < actual._dato:             # menor: a la izquierda
                if actual._izquierdo is None:
                    actual._izquierdo = nuevo
                    break
                actual = actual._izquierdo
            elif actual._dato < dato:           # mayor: a la derecha
                if actual._derecho is None:
                    actual._derecho = nuevo
                    break
                actual = actual._derecho
            else:                               # igual: no se repite
                return False
        self._tamano += 1
        return True

    def buscar(self, dato: T) -> Optional[T]:
        """Devuelve el dato igual al buscado, o None."""
        # O(h): baja por una sola rama.
        actual = self._raiz
        while actual is not None:
            if dato < actual._dato:
                actual = actual._izquierdo
            elif actual._dato < dato:
                actual = actual._derecho
            else:
                return actual._dato
        return None

    def minimo(self) -> T:
        """Devuelve el dato más pequeño (el más a la izquierda)."""
        # O(h)
        if self._raiz is None:
            raise IndexError("El árbol está vacío")
        return self._minimo_nodo(self._raiz)._dato

    def maximo(self) -> T:
        """Devuelve el dato más grande (el más a la derecha)."""
        # O(h)
        if self._raiz is None:
            raise IndexError("El árbol está vacío")
        actual = self._raiz
        while actual._derecho is not None:
            actual = actual._derecho
        return actual._dato

    def _minimo_nodo(self, nodo: NodoArbol[T]) -> NodoArbol[T]:
        """Devuelve el nodo más a la izquierda de un subárbol."""
        while nodo._izquierdo is not None:
            nodo = nodo._izquierdo
        return nodo

    def eliminar(self, dato: T) -> bool:
        """Elimina un dato. Devuelve False si no estaba."""
        # O(h)
        self._elimino = False
        self._raiz = self._eliminar(self._raiz, dato)
        if self._elimino:
            self._tamano -= 1
        return self._elimino

    def _eliminar(self, nodo: Optional[NodoArbol[T]], dato: T) -> Optional[NodoArbol[T]]:
        """Elimina recursivamente y devuelve la nueva raíz de ese subárbol."""
        if nodo is None:                        # caso base: no está
            return None
        if dato < nodo._dato:
            nodo._izquierdo = self._eliminar(nodo._izquierdo, dato)
            return nodo
        if nodo._dato < dato:
            nodo._derecho = self._eliminar(nodo._derecho, dato)
            return nodo
        self._elimino = True                    # este es el nodo a borrar
        if nodo._izquierdo is None:             # hoja o solo hijo derecho
            return nodo._derecho
        if nodo._derecho is None:               # solo hijo izquierdo
            return nodo._izquierdo
        # Dos hijos: copiar el menor de la derecha y borrar ese menor
        sucesor = self._minimo_nodo(nodo._derecho)
        nodo._dato = sucesor._dato
        nodo._derecho = self._eliminar(nodo._derecho, sucesor._dato)
        return nodo

    def esta_vacio(self) -> bool:
        """Dice si el árbol no tiene datos."""
        # O(1)
        return self._tamano == 0

    def __len__(self) -> int:
        """Permite usar len(arbol)."""
        # O(1)
        return self._tamano
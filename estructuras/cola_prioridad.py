from typing import Generic, TypeVar

from estructuras.cola import Cola

T = TypeVar("T")


class ColaPrioridad(Generic[T]):
    """Cola que atiende primero los elementos urgentes."""

    def __init__(self) -> None:
        """Crea las dos colas: urgentes y normales."""
        self._urgentes: Cola[T] = Cola()
        self._normales: Cola[T] = Cola()

    def encolar(self, dato: T, urgente: bool) -> None:
        """Agrega un elemento según su prioridad."""
        # O(1): utiliza una de las dos colas.
        if urgente:
            self._urgentes.encolar(dato)
        else:
            self._normales.encolar(dato)

    def desencolar(self) -> T:
        """Retira primero un elemento urgente, si existe."""
        # O(1): retira del frente de una de las colas.
        if not self._urgentes.esta_vacia():
            return self._urgentes.desencolar()

        if not self._normales.esta_vacia():
            return self._normales.desencolar()

        raise IndexError("La cola de prioridad está vacía")

    def frente(self) -> T:
        """Consulta el siguiente elemento que será atendido."""
        # O(1): consulta el frente de una de las colas.
        if not self._urgentes.esta_vacia():
            return self._urgentes.frente()

        if not self._normales.esta_vacia():
            return self._normales.frente()

        raise IndexError("La cola de prioridad está vacía")

    def esta_vacia(self) -> bool:
        """Indica si no hay elementos pendientes."""
        # O(1): consulta las dos colas.
        return (
            self._urgentes.esta_vacia()
            and self._normales.esta_vacia()
        )

    def __len__(self) -> int:
        """Devuelve la cantidad total de elementos."""
        # O(1): suma los tamaños de las dos colas.
        return len(self._urgentes) + len(self._normales)

    def __str__(self) -> str:
        """Muestra primero los urgentes y después los normales."""
        # O(n): recorre los elementos de las dos colas.
        texto = "Urgentes: "
        texto += self._mostrar_cola(self._urgentes)
        texto += "\nNormales: "
        texto += self._mostrar_cola(self._normales)
        return texto

    def _mostrar_cola(self, cola: Cola[T]) -> str:
        """Construye el texto de una cola sin modificarla."""
        texto = ""
        actual = cola._frente

        while actual is not None:
            texto += str(actual._dato)
            if actual._siguiente is not None:  # flecha, excepto después del último
                texto += " -> "
            actual = actual._siguiente

        if texto == "":
            return "(vacía)"
        return texto
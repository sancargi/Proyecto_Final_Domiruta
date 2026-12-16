from typing import Generic, Optional, TypeVar

from estructuras.lista_enlazada import ListaEnlazada

T = TypeVar("T")


class _EntradaHash(Generic[T]):
    """Representa una entrada de la tabla hash."""

    def __init__(self, clave: int, valor: T) -> None:
        """Crea una entrada con su clave y su valor."""
        self.clave = clave
        self.valor = valor


class TablaHash(Generic[T]):
    """Tabla hash con encadenamiento y redimensionamiento."""

    def __init__(self) -> None:
        """Crea una tabla con capacidad inicial de 11."""
        self._capacidad = 11
        self._elementos = 0
        self._tabla = [None] * self._capacidad

    def _funcion_hash(self, clave: int) -> int:
        """Calcula la posición de una clave."""
        return clave % self._capacidad

    def insertar(self, clave: int, valor: T) -> None:
        """Inserta un elemento o actualiza uno existente."""
        # O(n) en el peor caso por colisiones y redimensionamiento.
        posicion = self._funcion_hash(clave)
        cubeta = self._tabla[posicion]

        if cubeta is None:
            cubeta = ListaEnlazada()
            self._tabla[posicion] = cubeta

        actual = cubeta._cabeza

        while actual is not None:
            if actual._dato.clave == clave:
                actual._dato.valor = valor
                return
            actual = actual._siguiente

        cubeta.insertar_final(_EntradaHash(clave, valor))
        self._elementos += 1

        if self.factor_carga() > 0.75:
            self._redimensionar()

    def buscar(self, clave: int) -> Optional[T]:
        """Busca una clave y devuelve su valor o None."""
        # O(1) promedio; O(n) en el peor caso.
        posicion = self._funcion_hash(clave)
        cubeta = self._tabla[posicion]

        if cubeta is None:
            return None

        actual = cubeta._cabeza

        while actual is not None:
            entrada = actual._dato

            if entrada.clave == clave:
                return entrada.valor

            actual = actual._siguiente

        return None

    def eliminar(self, clave: int) -> bool:
        """Elimina una clave y devuelve True si existía."""
        # O(1) promedio; O(n) en el peor caso.
        posicion = self._funcion_hash(clave)
        cubeta = self._tabla[posicion]

        if cubeta is None:
            return False

        actual = cubeta._cabeza

        while actual is not None:
            entrada = actual._dato

            if entrada.clave == clave:
                cubeta.eliminar(entrada)
                self._elementos -= 1

                if cubeta.esta_vacia():
                    self._tabla[posicion] = None

                return True

            actual = actual._siguiente

        return False

    def factor_carga(self) -> float:
        """Calcula la proporción de elementos respecto a la capacidad."""
        # O(1): utiliza dos atributos.
        return self._elementos / self._capacidad

    def _es_primo(self, numero: int) -> bool:
        """Comprueba si un número es primo."""
        if numero < 2:
            return False

        divisor = 2

        while divisor * divisor <= numero:
            if numero % divisor == 0:
                return False
            divisor += 1

        return True

    def _siguiente_primo(self, numero: int) -> int:
        """Encuentra el siguiente número primo."""
        while not self._es_primo(numero):
            numero += 1

        return numero

    def _redimensionar(self) -> None:
        """Aumenta la capacidad y reubica todos los elementos."""
        # O(n + capacidad nueva): recorre y reubica los elementos.
        tabla_anterior = self._tabla
        capacidad_anterior = self._capacidad

        self._capacidad = self._siguiente_primo(self._capacidad * 2)
        self._tabla = [None] * self._capacidad

        for i in range(capacidad_anterior):
            cubeta = tabla_anterior[i]

            if cubeta is not None:
                actual = cubeta._cabeza

                while actual is not None:
                    entrada = actual._dato
                    posicion = self._funcion_hash(entrada.clave)

                    if self._tabla[posicion] is None:
                        self._tabla[posicion] = ListaEnlazada()

                    self._tabla[posicion].insertar_final(entrada)
                    actual = actual._siguiente

    def __len__(self) -> int:
        """Devuelve la cantidad de elementos almacenados."""
        # O(1): consulta el contador.
        return self._elementos
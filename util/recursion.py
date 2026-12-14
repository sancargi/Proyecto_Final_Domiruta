from typing import Any, Optional

from estructuras.nodo import Nodo

# Todas reciben un nodo (el inicio de la lista) y se llaman a sí mismas con el siguiente.
# Se usan con la cabeza de la lista, por ejemplo: sumar_valores(lista._cabeza)


def sumar_valores(nodo: Optional[Nodo[Any]]) -> float:
    """Suma el valor de todos los pedidos de una lista."""
    # Caso base: no hay más nodos, la suma es 0
    if nodo is None:
        return 0
    # Caso recursivo: valor de este pedido + suma del resto
    # Recursión lineal (después de la llamada queda pendiente la suma)
    return nodo._dato.valor + sumar_valores(nodo._siguiente)


def contar_urgentes(nodo: Optional[Nodo[Any]]) -> int:
    """Cuenta los pedidos urgentes de una lista."""
    # Caso base: no hay más nodos, hay 0 urgentes
    if nodo is None:
        return 0
    # Caso recursivo: 1 si este pedido es urgente (0 si no) + los urgentes del resto
    # Recursión lineal (queda pendiente la suma)
    if nodo._dato.urgente:
        return 1 + contar_urgentes(nodo._siguiente)
    return contar_urgentes(nodo._siguiente)


def buscar_recursivo(nodo: Optional[Nodo[Any]], dato: Any) -> bool:
    """Indica si un dato está en la lista."""
    # Caso base 1: llegamos al final y no lo encontramos
    if nodo is None:
        return False
    # Caso base 2: este nodo tiene el dato
    if nodo._dato == dato:
        return True
    # Caso recursivo: buscar en el resto
    # Recursión de cola (la llamada es lo último que se hace, no queda nada pendiente)
    return buscar_recursivo(nodo._siguiente, dato)


def invertir_lista(nodo: Optional[Nodo[Any]]) -> Optional[Nodo[Any]]:
    """Invierte la lista y devuelve la nueva cabeza."""
    # Caso base: lista vacía o con un solo nodo, ya está "invertida"
    if nodo is None or nodo._siguiente is None:
        return nodo
    # Caso recursivo: invertimos el resto; devuelve la nueva cabeza
    # Recursión lineal (después de la llamada se siguen cambiando punteros)
    nueva_cabeza = invertir_lista(nodo._siguiente)
    nodo._siguiente._siguiente = nodo  # el siguiente ahora apunta hacia atrás, a este nodo
    nodo._siguiente = None             # este nodo pasa a ser el último
    return nueva_cabeza
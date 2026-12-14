from typing import Any


class Operacion:
    """Operación del operador, guardada en la pila para poder deshacerla."""

    def __init__(self, tipo: str, dato_afectado: Any, estado_anterior: Any) -> None:
        """Crea una operación."""
        self.tipo = tipo                    # qué se hizo: "crear", "cancelar"...
        self.dato_afectado = dato_afectado  # sobre qué se hizo
        self.estado_anterior = estado_anterior  # cómo estaba antes (sirve para deshacer)
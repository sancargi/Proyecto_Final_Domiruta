from typing import Optional

from estructuras.cola_prioridad import ColaPrioridad
from estructuras.pila import Pila
from modelo.pedido import Pedido, EstadoPedido
from modelo.operacion import Operacion


class GestorPedidos:
    """Administra los pedidos y permite deshacer operaciones."""

    def __init__(self) -> None:
        """Inicializa la cola de pedidos y la pila de operaciones."""
        self._cola: ColaPrioridad[Pedido] = ColaPrioridad()
        self._historial_operaciones: Pila[Operacion] = Pila()

    def crear_pedido(self, pedido: Pedido) -> None:
        """Registra un pedido nuevo en la cola de prioridad."""
        # O(1) promedio.
        self._cola.encolar(pedido, pedido.urgente)
        self._historial_operaciones.apilar(
            Operacion("crear", pedido, None)
        )

    def asignar_siguiente(self) -> Optional[Pedido]:
        """Asigna el siguiente pedido que esté en espera."""
        # O(1) por pedido; puede ser O(n) si hay pedidos cancelados.
        while not self._cola.esta_vacia():
            pedido = self._cola.desencolar()

            if pedido.estado == EstadoPedido.EN_ESPERA:
                estado_anterior = pedido.estado
                pedido.estado = EstadoPedido.ASIGNADO

                self._historial_operaciones.apilar(
                    Operacion("asignar", pedido, estado_anterior)
                )

                return pedido

        return None

    def cancelar_pedido(self, pedido: Pedido) -> bool:
        """Cancela un pedido que esté en espera o asignado."""
        # O(1): cambia el estado y apila la operación.
        if pedido.estado not in (
            EstadoPedido.EN_ESPERA,
            EstadoPedido.ASIGNADO
        ):
            return False

        estado_anterior = pedido.estado
        pedido.estado = EstadoPedido.CANCELADO

        self._historial_operaciones.apilar(
            Operacion("cancelar", pedido, estado_anterior)
        )

        return True

    def deshacer(self) -> bool:
        """Revierte la última operación realizada."""
        # O(1), sin contar la inserción en la cola.
        if self._historial_operaciones.esta_vacia():
            return False

        operacion = self._historial_operaciones.desapilar()
        pedido = operacion.dato_afectado

        if operacion.tipo == "crear":
            pedido.estado = EstadoPedido.CANCELADO

        elif operacion.tipo == "cancelar":
            pedido.estado = operacion.estado_anterior

        elif operacion.tipo == "asignar":
            pedido.estado = operacion.estado_anterior
            self._cola.encolar(pedido, pedido.urgente)

        return True

    def ver_cola(self) -> str:
        """Muestra los pedidos pendientes por prioridad."""
        # O(n): recorre los elementos para construir el texto.
        return str(self._cola)

    def esta_vacia(self) -> bool:
        """Indica si no hay pedidos pendientes en la cola."""
        # O(1).
        return self._cola.esta_vacia()

    def __len__(self) -> int:
        """Devuelve la cantidad de pedidos que están en la cola."""
        # O(1).
        return len(self._cola)

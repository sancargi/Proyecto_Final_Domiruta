from enum import Enum


class EstadoPedido(Enum):
    """Estados posibles de un pedido."""

    EN_ESPERA = 1
    ASIGNADO = 2
    ENTREGADO = 3
    CANCELADO = 4


class Pedido:
    """Pedido de un cliente."""

    def __init__(self, id: int, codigo_cliente: int, descripcion: str,
                 valor: float, barrio_destino: str, urgente: bool) -> None:
        """Crea un pedido nuevo, que empieza EN_ESPERA."""
        self.id = id
        self.codigo_cliente = codigo_cliente  # une el pedido con su cliente
        self.descripcion = descripcion
        self.valor = valor
        self.barrio_destino = barrio_destino
        self.urgente = urgente
        self.estado = EstadoPedido.EN_ESPERA  # todo pedido nuevo empieza en espera

    def __str__(self) -> str:
        """Texto para imprimir el pedido."""
        return f"Pedido {self.id}: {self.descripcion} - ${self.valor} ({self.estado.name})"
class Cliente:
    """Cliente de DomiRuta. Se compara solo por su código."""

    def __init__(self, codigo: int, nombre: str, telefono: str, barrio: str) -> None:
        """Crea un cliente."""
        self.codigo = codigo  # llave para buscar y ordenar
        self.nombre = nombre
        self.telefono = telefono
        self.barrio = barrio

    def __lt__(self, otro: "Cliente") -> bool:
        """Permite cliente1 < cliente2 (compara códigos)."""
        return self.codigo < otro.codigo

    def __eq__(self, otro: object) -> bool:
        """Permite cliente1 == cliente2 (mismo código)."""
        return isinstance(otro, Cliente) and self.codigo == otro.codigo

    def __str__(self) -> str:
        """Texto para imprimir el cliente."""
        return f"{self.codigo} - {self.nombre} ({self.barrio})"
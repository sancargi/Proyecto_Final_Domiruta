from estructuras.arbol_bst import ArbolBST


def mostrar(dato) -> None:
    """Imprime un dato seguido de un espacio, sin salto de línea."""
    print(dato, end=" ")


arbol = ArbolBST()
for n in [50, 30, 70, 20, 40, 60, 80]:
    arbol.insertar(n)

print("Preorden:  ", end=" "); arbol.preorden(mostrar); print()    # 50 30 20 40 70 60 80
print("Inorden:   ", end=" "); arbol.inorden(mostrar); print()     # 20 30 40 50 60 70 80
print("Postorden: ", end=" "); arbol.postorden(mostrar); print()   # 20 40 30 60 80 70 50
print("Niveles:   ", end=" "); arbol.por_niveles(mostrar); print() # 50 30 70 20 40 60 80
print("Mínimo y máximo:", arbol.minimo(), arbol.maximo())  # 20 80
print("Altura:", arbol.altura())            # 3
print("Nodos:", arbol.contar_nodos())       # 7
print("Hojas:", arbol.contar_hojas())       # 4
print("Rango 35-65:", end=" "); arbol.en_rango(35, 65, mostrar); print()  # 40 50 60

arbol.eliminar(20)   # caso hoja
arbol.eliminar(70)   # caso dos hijos
print("Tras eliminar 20 y 70:", end=" "); arbol.inorden(mostrar); print()  # 30 40 50 60 80
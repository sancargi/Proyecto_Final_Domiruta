# Análisis - DomiRuta

## Fase 1: Listas y recursión

### Límite de recursión de Python
Python limita la profundidad de recursión a unas 1000 llamadas
(se consulta con `sys.getrecursionlimit()`). Las funciones de
`util/recursion.py` (`sumar_valores`, `contar_urgentes`,
`buscar_recursivo` e `invertir_lista`) hacen una llamada recursiva
por cada nodo de la lista. Por eso, si la lista tiene más de
aproximadamente 1000 elementos, Python lanza un `RecursionError`.
Para el historial de un cliente esto no es un problema, porque
tiene pocos pedidos.
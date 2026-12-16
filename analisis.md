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

## Fase 2: Experimento lista enlazada vs. tabla hash

Se cargaron 10 000 clientes con códigos aleatorios (sin repetir) y se
midieron 1 000 búsquedas por código con `time.perf_counter()`. Los
clientes buscados se repartieron por toda la lista (uno de cada diez),
para que la comparación fuera justa.

| Estructura      | Tiempo de 1 000 búsquedas | Encontrados |
|-----------------|---------------------------|-------------|
| Lista enlazada  | 0.5551 s                  | 1000        |
| Tabla hash      | 0.0005 s                  | 1000        |

La tabla hash fue unas 1046 veces más rápida. Los tiempos cambian
según el computador, pero la diferencia es siempre muy grande.

**Interpretación:**
- En la lista enlazada, buscar un cliente obliga a recorrer los nodos
  uno por uno, así que cada búsqueda es O(n).
- En la tabla hash, el código se convierte en una posición con
  `codigo % capacidad` y se va directo a ella, así que cada búsqueda
  es O(1) en promedio.
- La tabla se redimensionó varias veces al cargar los clientes y
  terminó con capacidad 25717, por lo que el factor de carga final fue
  de unos 0.39. Con esa carga las listas de cada posición son muy
  cortas, y por eso la búsqueda es casi directa.

  ## Fase 3: Árbol binario de búsqueda

El directorio de clientes usa el árbol binario de búsqueda para generar
los reportes ordenados. La tabla hash se mantiene para buscar por código
en O(1) promedio, y el árbol se usa para el reporte ordenado (recorrido
inorden) y el reporte por rango de códigos.

Las operaciones `insertar`, `buscar`, `eliminar`, `minimo` y `maximo`
cuestan O(h), donde h es la altura del árbol. Si los códigos se insertan
al azar, la altura es cercana a log n. Si se insertan ya ordenados
(1, 2, 3...), el árbol queda como una línea y h es igual a n.

El árbol no se balancea. Con códigos en orden ascendente y más de unos
1000 clientes, los métodos recursivos (`altura`, `contar_nodos`,
recorridos y `eliminar`) superarían el límite de recursión de Python y
lanzarían `RecursionError`.
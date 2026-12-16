# DomiRuta Manizales

Sistema de gestión de domicilios en Python, con las estructuras de datos
construidas desde cero (sin usar las colecciones del lenguaje).

Proyecto final de Estructuras de datos aplicadas (230G8F),
Universidad de Caldas.

## Integrantes
- Juan Jose Farfan Serna
- Santiago Cardona Giraldo

## Versión de Python
Python 3.13 

## Cómo ejecutarlo
Desde la carpeta raíz del proyecto: python main.py

Para ejecutar las pruebas (los 6 casos mínimos): python pruebas.py

Para ejecutar el experimento lista enlazada vs. tabla hash: python experimento.py

## Menú principal
| Opción | Qué hace |
|--------|----------|
| 1 | Registrar un cliente (código, nombre, teléfono y barrio) |
| 2 | Buscar un cliente por código (usa la tabla hash) |
| 3 | Crear un pedido; entra a la cola de prioridad y al historial del cliente |
| 4 | Asignar el siguiente pedido (los urgentes se atienden primero) |
| 5 | Cancelar un pedido por su número |
| 6 | Ver la cola de espera (urgentes y normales) |
| 7 | Deshacer la última operación |
| 8 | Ver el historial de un cliente, con su total y cuántos pedidos son urgentes |
| 9 | Reporte de clientes ordenados por código (árbol binario de búsqueda) |
| 10 | Reporte de clientes dentro de un rango de códigos |
| 0 | Salir |

## Estructuras implementadas
| Estructura | Archivo | Uso en el sistema |
|------------|---------|-------------------|
| Nodo | `estructuras/nodo.py` | Base de las estructuras enlazadas |
| Lista enlazada | `estructuras/lista_enlazada.py` | Historial de pedidos de cada cliente |
| Pila | `estructuras/pila.py` | Deshacer operaciones |
| Cola | `estructuras/cola.py` | Recorrido por niveles del árbol |
| Cola de prioridad | `estructuras/cola_prioridad.py` | Pedidos en espera (urgentes primero) |
| Tabla hash | `estructuras/tabla_hash.py` | Búsqueda de clientes por código |
| Árbol binario de búsqueda | `estructuras/arbol_bst.py` | Directorio ordenado de clientes |

Las funciones recursivas están en `util/recursion.py`.

## Estructura del proyecto
```
estructuras/   biblioteca propia de estructuras de datos
modelo/        clases del negocio (Cliente, Pedido, Operacion)
servicios/     lógica que combina las estructuras
util/          funciones recursivas
docs/          diagrama de clases
main.py        menú principal
pruebas.py     casos de prueba
experimento.py experimento lista enlazada vs. tabla hash
ANALISIS.md    análisis de resultados
```

## Etiquetas del repositorio
- `v1-listas`: nodos, lista enlazada y recursión
- `v2-lineales`: pilas, colas y tabla hash
- `v3-arboles`: árbol binario de búsqueda y reportes

# Diseño de la cola de triaje

## Estructura de datos

`TriageQueue` mantiene tres `collections.deque` en un diccionario ordenado
por nivel: 1, 2 y 3. `enqueue()` añade al final de la cola del nivel;
`dequeue()` busca la primera cola no vacía y extrae de su inicio. `peek()`
hace la misma búsqueda sin extraer. El orden FIFO se define por el
orden de registro en la cola, no por el reloj de `arrived_at`.

Con tres niveles fijos, `enqueue()`, `dequeue()` y `peek()` cuestan
O(1): la búsqueda inspecciona como máximo tres colas. `stats()` también
cuesta O(1), pues consulta tres longitudes. `list_queue()` recorre los
pacientes en orden de atención y devuelve una lista nueva: O(n) en
tiempo y espacio adicional, donde n es el número de pacientes en espera.

Un `heapq` con entradas `(nivel, contador, paciente)` también respeta el
FIFO, pero insertar y extraer cuestan O(log n) en el peor caso. Consultar
la raíz cuesta O(1), pero la representación interna no está completamente
ordenada: ordenar una copia para listar cuesta O(n log n). Una lista
ordenada permite consultar el primer elemento en O(1), pero insertar
o quitar al principio puede requerir desplazar O(n) elementos. Las tres
colas son más sencillas para un conjunto fijo de niveles.

## Concurrencia

La CLI actual usa un solo hilo. Si varios workers compartieran una
instancia, usaría un único `threading.Lock` por cola de triaje (no un
lock por nivel), compartido por las cinco operaciones:

1. `enqueue()` adquiere el lock, añade al final de la cola del nivel y
   libera el lock.
2. `dequeue()` adquiere el mismo lock **antes** de buscar. Sin soltarlo,
   comprueba los niveles en orden 1, 2, 3, extrae el primer paciente
   disponible o lanza `IndexError` si no hay ninguno. El bloque
   `with` libera el lock incluso si hay una excepción. El worker
   procesa al paciente fuera del lock.
3. `peek()`, `list_queue()` y `stats()` mantienen el lock durante toda
   su lectura para que cada resultado refleje un estado coherente.
   `peek()` no reserva un paciente: para reclamarlo se usa `dequeue()`.

Si el worker que encola al paciente crítico obtiene primero el lock,
ese paciente ya estará en la cola de nivel 1 cuando el otro worker
haga la selección. Si el worker que extrae obtiene primero el lock,
terminará la extracción antes de que pueda registrarse el crítico.
No se interrumpe una atención ya asignada. Como la selección y la
extracción son indivisibles frente a otros workers, dos llamadas a
`dequeue()` no pueden extraer la misma entrada.

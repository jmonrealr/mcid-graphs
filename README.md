# Matemáticas Discretas
## Proyecto formativo final
### Modelado, análisis y optimización de redes mediante teoría de grafos

## Guía de uso del código

Este repositorio contiene una implementación en Python para analizar una red no dirigida y ponderada. El programa calcula rutas mínimas desde `V10`, comprueba la planaridad, busca el subgrafo `K3,3` especificado y compara dos estrategias voraces de coloreado.

### Archivos

| Archivo | Descripci?n |
| :--- | :--- |
| `main.py` | Lectura del CSV y flujo principal de análisis y visualización. |
| `resources/comunicaciones.csv` | Lista de enlaces con las columnas `origen`, `destino` y `peso`. |
| `grafo.py` | Clase `Grafo`: construcción, visualización, planaridad y coloreado. |
| `vertice.py` | Clase `Vertice`: vecinos, pesos, estado de Dijkstra y canal asignado. |
| `algoritmo.py` | Dijkstra, reconstrucción de rutas y presentación de resultados. |
| `requirements.txt` | Dependencias de Python necesarias para ejecutar el proyecto. |

### Requisitos y ejecución

Se requiere Python 3.`x`. Desde la carpeta raíz del proyecto, instala las dependencias declaradas en `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

Despu?s inicia el programa:

```bash
python main.py
```

Al ejecutar el proyecto lee el archivo de `resources/comunicaciones.csv` y ejecuta el análisis. El archivo debe tener el encabezado `origen,destino,peso`; cada fila define un enlace y su peso entero positivo. Si el encabezado o una fila no son válidos, el programa informa el error y finaliza.

Al cargar el archivo, el programa construye la red, imprime sus características, calcula las rutas mínimas desde `V10`, analiza la planaridad y el subgrafo `K3,3`, y compara dos estrategias de coloreado.

### Estructura y algoritmos

`main.py` lee las aristas `(origen, destino, peso)` desde `resources/comunicaciones.csv` mediante `csv.DictReader` y construye la red con cada fila válida. `Grafo.agregar_arista` agrega cada conexión en ambas direcciones y rechaza pesos que no sean enteros positivos y lazos. El peso representa la latencia o distancia del enlace.

`dijkstra(grafo, origen)` reinicia el estado de los vértices y calcula las distancias mínimas usando una cola de prioridad. `obtener_ruta(grafo, destino)` reconstruye la ruta a partir de los predecesores; `mostrar_resultados(grafo)` imprime los resultados.

`Grafo.analizar_planaridad()` usa `networkx.check_planarity` y devuelve el resultado junto con un certificado o contraejemplo. `Grafo.verificar_k33()` comprueba específicamente las conexiones entre los dos conjuntos de vértices definidos en ese método. `colorear_largest_first()` y `colorear_smallest_last()` producen asignaciones voraces; `verificar_coloreado()` comprueba que los extremos de cada arista tengan colores distintos.

### Alcance de esta versión

La red se carga desde `resources/comunicaciones.csv`; las dependencias están listadas en `requirements.txt`. El análisis de planaridad no modifica la red ni busca una eliminaci?n de aristas que la vuelva plana. Los dos m?todos de coloreado son heur?sticas: una asignaci?n v?lida no implica que use el m?nimo n?mero posible de colores. Las figuras se muestran en pantalla y no se guardan autom?ticamente.

## Documento 
* **Modalidad:** Equipos de dos integrantes
* **Exposición:** Máximo 20 minutos por equipo (incluidas las preguntas)
* **Entrega y presentación:** 27 de noviembre

---

## 1. Objetivo

Aplicar los fundamentos de la teoría de grafos para modelar y resolver problemas de optimización y asignación de recursos mediante algoritmos computacionales. El proyecto integra tres temas: caminos de longitud mínima, grafos planos y coloreado de grafos.

Cada equipo desarrollará una solución en Python, analizará matemáticamente los resultados y comunicará sus hallazgos mediante un reporte técnico y una presentación oral.

---

## 2. Descripción general

Cada equipo recibirá un problema de aplicación diferente, acompañado de un conjunto de datos que representa una red mediante un grafo. Los tres problemas poseen una dificultad matemática y computacional comparable, aunque corresponden a contextos distintos.

Cada grafo proporcionado contiene:
* 22 vértices y 40 aristas.
* Conexiones no dirigidas y pesos enteros positivos.
* Una estructura conexa y no plana.
* Un archivo CSV con las columnas `origen`, `destino` y `peso`.

La solución deberá abordar los siguientes componentes:
1. **Caminos de longitud mínima:** calcular rutas óptimas mediante el algoritmo.
2. **Grafos planos:** determinar la planaridad, justificar el resultado y modificar la red para obtener un grafo plano.
3. **Coloreado de grafos:** asignar recursos a los vértices de manera que no existan conflictos entre vértices adyacentes.

---

## 3. Problemas asignados

### 3.2. Equipo 2. Diseño y optimización de una red de comunicaciones

* **Contexto:** Una organización dispone de una infraestructura de comunicaciones formada por servidores y dispositivos interconectados. Los enlaces presentan distintas latencias de transmisión. Se requiere optimizar las rutas de comunicación, estudiar la topología y asignar canales que eviten interferencias bajo un modelo simplificado.
* **Objetivo:** Determinar las rutas de menor latencia, analizar la planaridad de la topología y asignar canales a los nodos de comunicación.

**Actividades específicas:**
1. Construir el grafo a partir del archivo CSV asignado.
2. Calcular las rutas de menor latencia desde el servidor principal, identificado como `V10`, hacia todos los demás nodos.
3. Determinar si la topología es plana y justificar el resultado.
4. Proponer una modificación de los enlaces para obtener una topología plana y conexa.
5. Asignar canales mediante coloreado de vértices. Para este modelo simplificado se supondrá que dos nodos directamente conectados no pueden utilizar el mismo canal.
6. Analizar las consecuencias de la modificación de enlaces y la utilidad de la asignación obtenida.

* **Resultado esperado:** Una propuesta que identifique rutas eficientes, analice restricciones estructurales y asigne canales sin conflictos según el modelo establecido.

---

## 4. Requerimientos técnicos comunes

### 4.1. Parte A. Construcción y análisis del grafo
* Cargar el conjunto de datos correspondiente al equipo.
* Construir el grafo utilizando Python.
* Verificar la cantidad de vértices y aristas y comprobar que el grafo sea conexo.
* Obtener una representación visual con vértices, aristas y pesos.
* Identificar y describir las características matemáticas relevantes del grafo.

### 4.2. Parte B. Caminos de longitud mínima
Utilizar Dijkstra para encontrar los caminos mínimos desde el vértice de origen asignado hacia todos los demás vértices. Se deberá:
* Presentar una tabla con destinos, distancias mínimas y rutas correspondientes.
* Mostrar gráficamente al menos tres rutas mínimas seleccionadas.
* Explicar el funcionamiento del algoritmo mediante un ejemplo que describa al menos cuatro iteraciones.
* Interpretar los resultados en el contexto del problema.

> **Nota:** No será suficiente mostrar únicamente los valores devueltos por una biblioteca.

### 4.3. Parte C. Análisis de planaridad
* Comprobar si el grafo original es plano.
* Justificar la respuesta mediante conceptos matemáticos e identificar una obstrucción estructural cuando el grafo no sea plano.
* Proponer la eliminación de uno o más enlaces para obtener un grafo plano, procurando conservar la conectividad.
* Verificar computacionalmente la planaridad y conectividad del grafo modificado.
* Mostrar una representación plana del grafo modificado.
* Verificar la fórmula de Euler, $V - E + F = 2$, para el grafo plano y conexo resultante, donde $F$ incluye la cara exterior.
* Comparar los caminos mínimos antes y después de eliminar los enlaces, e interpretar los cambios.

> **Nota:** No será obligatorio demostrar que se eliminó la cantidad mínima posible de enlaces. Un dibujo con cruces no demuestra, por sí mismo, que un grafo sea no plano.

### 4.4. Parte D. Coloreado de grafos
Aplicar el coloreado al grafo original para resolver el problema de asignación de recursos. Se deberá:
* Aplicar al menos dos estrategias distintas de coloreado voraz.
* Representar gráficamente los colores asignados.
* Verificar que ningún par de vértices adyacentes tenga el mismo color.
* Comparar la cantidad de colores utilizada por las estrategias.
* Interpretar los colores como ventanas de atención, canales o turnos, según el caso.
* Justificar cuál es la mejor solución de las obtenidas.

> **Nota:** La cantidad de colores de un algoritmo voraz no necesariamente coincide con el número cromático $\chi(G)$. No será obligatorio demostrar que se obtuvo el coloreado óptimo.

---

## 5. Herramientas de desarrollo

La implementación deberá realizarse en **Python**. Se permite utilizar **NetworkX** para la representación y análisis de grafos, **Matplotlib** para visualizar resultados y **Pandas** para procesar los datos. También podrán utilizarse otras bibliotecas debidamente justificadas.

Se permite emplear las funciones de NetworkX para Dijkstra, planaridad y coloreado. No obstante, cada equipo deberá explicar los fundamentos matemáticos de los procedimientos y demostrar que comprende cómo se obtienen e interpretan los resultados.

El código deberá estar organizado, documentado y ser reproducible. La ejecución debe poder realizarse a partir del archivo CSV entregado, sin modificar manualmente las conexiones dentro del conjunto de datos original.

---

## 6. Productos entregables

### 6.1. Entregable 1. Código fuente
Entregar un archivo `.py` o `.ipynb` con la carga y validación de datos, construcción del grafo, aplicación de algoritmos, análisis y visualizaciones. Incluir las dependencias y las instrucciones mínimas necesarias para reproducir los resultados.

### 6.2. Entregable 2. Reporte técnico en PDF
El reporte deberá contener:
1. Portada con los nombres de ambos integrantes.
2. Introducción y contextualización del problema.
3. Objetivo y planteamiento matemático.
4. Descripción del grafo y sus características.
5. Metodología y algoritmos utilizados.
6. Resultados del cálculo de caminos mínimos.
7. Análisis de planaridad y modificación de la red.
8. Coloreado y asignación de recursos.
9. Discusión de resultados y limitaciones.
10. Conclusiones.
11. Referencias bibliográficas.

Se deberán presentar las tablas, figuras y explicaciones necesarias para justificar los resultados. No es necesario copiar el código fuente completo dentro del reporte.

### 6.3. Entregable 3. Presentación oral
La exposición tendrá una duración máxima de 20 minutos. Ambos integrantes deberán participar y demostrar dominio de la solución completa.

---

## 7. Criterios de evaluación

| Criterio | Puntos |
| :--- | :---: |
| Contextualización del problema y modelado del grafo | 10 |
| Caminos mínimos: implementación, resultados y análisis | 20 |
| Planaridad: análisis matemático y modificación de la red | 20 |
| Coloreado: estrategias, validación y asignación de recursos | 20 |
| Calidad y reproducibilidad del código | 10 |
| Reporte técnico y análisis de resultados | 10 |
| Presentación oral y defensa del trabajo | 10 |
| **Total** | **100** |

---

## 8. Instrucciones generales

* El proyecto deberá realizarse en equipos de dos integrantes y entregarse y presentarse el **27 de noviembre**. Cada equipo trabajará únicamente con el problema y conjunto de datos asignados.
* Los resultados deberán obtenerse mediante una implementación reproducible en Python y acompañarse de explicaciones matemáticas suficientes para demostrar la comprensión de los algoritmos. No se aceptarán soluciones que presenten exclusivamente resultados generados por bibliotecas sin justificar su funcionamiento o interpretación.
* Los pesos son datos sintéticos y se interpretarán como distancias o latencias según el caso. Los tres problemas corresponden a modelos simplificados: no es necesario obtener información geográfica ni datos de infraestructura real. En particular, la planaridad es una propiedad de la estructura del grafo y no depende de que sus aristas se crucen en un dibujo concreto.
* Todas las tablas, figuras y conclusiones del reporte deberán ser consistentes con la ejecución del código. Durante la exposición, se solicitarán explicaciones sobre los algoritmos, las decisiones de modelado y los resultados. Se evaluará tanto el funcionamiento de la solución como el análisis matemático y el dominio conceptual de ambos integrantes.
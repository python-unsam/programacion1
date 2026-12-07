[Contenidos](../Contenidos.md) \| [Anterior (4 Búsqueda binaria)](04_BusqBinaria.md) \| [Próximo (6 Gráficos de complejidad)](06_graficos_de_complejidad.md)

# 7.5 Complejidad de algoritmos

### Resumen de algoritmos de Búsqueda

1. La búsqueda de un elemento en una secuencia es un algoritmo básico pero importante. El problema que intenta resolver puede plantearse de la siguiente manera: dada una secuencia de valores y un valor, devolver el índice del valor en la secuencia, si se encuentra; de no encontrarse el valor en la secuencia, señalarlo apropiadamente.

2. Una de las formas de resolver el problema es mediante la **búsqueda lineal**, que consiste en ir revisando uno a uno los elementos de la secuencia y comparándolos con el elemento a buscar. Este algoritmo no requiere que la secuencia se encuentre ordenada, y la cantidad de comparaciones que realiza es proporcional a `len(secuencia)`.

3. Cuando la secuencia sobre la que se quiere buscar está ordenada, se puede utilizar el algoritmo de **búsqueda binaria**. Al estar ordenada la secuencia, se puede descartar en cada paso la mitad de los elementos, quedando entonces con una eficiencia algorítmica proporcional a `log2(len(secuencia))`.

El análisis del comportamiento de un algoritmo puede ser muy engañoso si se tiene en cuenta el mejor caso, por eso suele ser mucho más ilustrativo tener en cuenta el **peor caso**. En algunos casos particulares podrá ser útil tener en cuenta, además, el **caso promedio**.

## Complejidad de algoritmos

En las ciencias de la computación, el análisis de algoritmos es el proceso que permite determinar la complejidad de un algoritmo. Esta complejidad está típicamente medida en unidades de tiempo, o, análogamente, en la cantidad de operaciones que realiza el procesador antes de dar la respuesta. Esto permite comparar la eficiencia de diferentes algoritmos. Optimizar la eficiencia de los algoritmos es central en la tarea de programar. Un algoritmo ineficiente puede no servir para nada. Esto es obvio en algoritmos que corren en tiempo real (imaginemos un algoritmo que conduce un vehículo y tarda demasiado en detectar a un peatón), pero también es importante en otros algoritmos.

Escribir programas eficientes no es una tarea sencilla. Muchas veces, las soluciones más directas no son las más eficientes. Los algoritmos más eficientes suelen aprovechar sutilezas que no son simples de comprender de un vistazo. En muchos casos hay que incrementar la complejidad conceptual de un algoritmo para disminuir la complejidad computacional.

Por ejemplo, buscar la posición de un número en una lista recorriendo la lista lugar a lugar (búsqueda secuencial) demanda una cantidad de operaciones proporcional a la longitud de la lista (por cada elemento de la lista hacemos algunas operaciones fijas: comparar el elemento contra la clave, incrementar un contador, etc.). Solemos decir que el algoritmo de búsqueda secuencial tiene una complejidad que escala linealmente con la longitud de la lista (ya que toma un tiempo `f(n)`, donde `f` es una función lineal en `n`, la longitud de la lista). De aquí que los algoritmos de búsqueda "secuencial" se llamen también algoritmos de búsqueda "lineal".

No vamos a distinguir aquí si `f(n) = 3*n + 5` o `f(n) = 2*n + 18`. No nos importan las constantes: simplemente diremos que `f(n)` es lineal en `n`. En la literatura esto se escribe `f(n) = O(n)` y se lee *"la función f tiene orden n"*, o *"f es un O de n"*.

En cambio, la búsqueda binaria que vimos anteriormente, si bien es conceptualmente más compleja, resulta mucho más eficiente. Dada una clave y una lista ordenada, este algoritmo aprovecha el orden de la lista para no tener que comparar la clave con todos los elementos. En un primer paso compara con el elemento central de la lista y descarta toda una mitad de la lista realizando una sola comparación. No es obvio cómo calcular la complejidad de este método, pero en la [Sección 7.4](04_BusqBinaria.md#cuántas-comparaciones-hace-este-programa) explicamos que si la lista tiene longitud `n = 2^k`, el algoritmo de búsqueda binaria realiza a lo sumo `log2(n) + 1 = k + 1` comparaciones antes de dar la respuesta (hacé un ejemplo con `n = 2^3 = 8` o `n = 2^4 = 16` para convencerte). En general, procediendo de esta forma el algoritmo encuentra la posición de la clave en `O(log2(n))` pasos. Decimos en este caso que el algoritmo requiere tiempo logarítmico.

Comparando la función `f(n) = n` con `g(n) = log2(n)` para valores grandes de `n` resulta claro que la búsqueda binaria es mucho más eficiente que la búsqueda secuencial para listas ordenadas. En el siguiente gráfico se ve que, aun para valores chicos de `n`, la diferencia es grande: para `n = 16`, `log2(n)` vale apenas 4. En la próxima sección te vamos a proponer que hagas esta comparación gráficamente con los algoritmos de búsqueda.

![Comparación de una función lineal y una logarítmica](./lin_log.png)

### Un algoritmo cuadrático

Para dar un último ejemplo, supongamos que dada una lista de números (de longitud `n`) y un valor `m` queremos ver si `m = p*q` con `p` y `q` en la lista dada. Consideremos el siguiente algoritmo:

```python
for p in lista:
    for q in lista:
        if m == p*q:
            print(f'{m} = {p} * {q}')
```

Este algoritmo realiza una comparación (`m == p*q`) para cada elemento `p` y cada elemento `q` de la lista. Es decir, realiza `n*n = n^2` comparaciones. Es un algoritmo cuadrático. Su complejidad es `O(n^2)`.

En el siguiente gráfico comparamos el crecimiento de una función lineal (`n`) con el de una cuadrática (`n^2`):

![Comparación de una función lineal y una cuadrática](./lin_cuad.png)

### Complejidad en el peor caso

El término análisis de algoritmos fue acuñado por Donald Knuth, uno de los fundadores de las ciencias de la computación. El análisis de algoritmos es una parte de la teoría de la complejidad computacional que no solo estudia la complejidad de los algoritmos sino la de los problemas computacionales (la pregunta general de la teoría de la complejidad no sería cuál es la complejidad de la búsqueda secuencial o binaria, sino cuál es la complejidad mínima que puede tener un algoritmo que realice la tarea de buscar un elemento en una lista ordenada). En general, y sin mencionarlo, hablamos de la complejidad en el peor caso de un algoritmo. En algunos casos puede ocurrir que la búsqueda secuencial sea más eficiente que la búsqueda binaria (por ejemplo, considerá el caso en que el elemento buscado es justo el primer elemento de la lista, ¿cuánto tarda cada método?). Al hablar de la complejidad de un algoritmo (salvo que se mencione otra cosa) hablamos del tiempo que tarda ese algoritmo en el peor caso posible.

### Estructuras de datos y Tipos Abstractos de Datos

El diseño de un algoritmo eficiente para resolver un problema requiere comprender profundamente los datos que este algoritmo manipulará para poder diseñar adecuadamente las estructuras de datos que los contendrán. El diseño de algoritmos eficientes requiere del diseño simultáneo de algoritmos y estructuras de datos adecuadas. Diferentes estructuras de datos son adecuadas para diferentes tipos de aplicaciones y algunas estructuras están diseñadas especialmente para un problema concreto. Una estructura de datos eficiente puede ser la clave para el diseño de un algoritmo eficiente.

La estructura lógica de las estructuras de datos se llama Tipo Abstracto de Datos (TAD). Estos TAD son el modelo matemático de las estructuras de datos. Un TAD es una abstracción del tipo de datos: define su comportamiento desde el punto de vista de quien lo usa pero no dice cómo lo hace, no se mete en la implementación. Una estructura de datos concreta surge idealmente de la implementación de un TAD.

## Ejercicios:

### Ejercicio 7.12: Insertar un elemento en una lista
Uno de los problemas de la búsqueda binaria es que requiere que la lista esté ordenada. Si la lista se encuentra ordenada podemos mantener el orden evitando adjuntar nuevos elementos de forma desordenada.

Usando lo que hiciste en el [Ejercicio 7.11](../07_Organizacion/04_BusqBinaria.md#ejercicio-711-búsqueda-binaria), agregale al archivo `bbin.py` una función `insertar(lista, x)` que reciba una lista ordenada y un elemento. Si el elemento se encuentra en la lista solamente debe devolver su posición; si no se encuentra en la lista, lo debe insertar en la posición correcta para mantener el orden y devolver su posición (no debe devolver la lista). Su funcionamiento debería ser así:

```python
>>> lista = [1, 2, 3]
>>> insertar(lista, 2)
1
>>> print(lista)
[1, 2, 3]
>>> insertar(lista, 4)
3
>>> print(lista)
[1, 2, 3, 4]
```

### Ejercicio 7.13: Calcular la complejidad de dos resoluciones de `propagar`
Ahora que tenés algunas herramientas teóricas más, volvé a leer las dos versiones de `propagar` que analizamos en la [Sección 6.6](../06_Aleatoriedad/06_Repaso.md#análisis-de-alternativas-para-propagar) (en el [Ejercicio 6.28](../06_Aleatoriedad/06_Repaso.md#ejercicio-628-propagar-a-vecinos) y el [Ejercicio 6.29](../06_Aleatoriedad/06_Repaso.md#ejercicio-629-propagar-como-el-auto-fantástico)) y compará sus complejidades. Recordá que `propagar(l)` recibe una lista de fósforos (`1` encendido, `0` nuevo, `-1` quemado) y propaga el fuego desde cada fósforo encendido a los fósforos nuevos vecinos, hasta que lo frena un fósforo quemado o el borde de la lista. Si no hiciste esos ejercicios, acá van las dos versiones (simplificadas):

Versión 1 (del Ejercicio 6.28): repite una pasada que enciende los vecinos inmediatos de cada fósforo encendido, mientras haya algún cambio.

```python
def propagar_al_vecino(l):
    modif = False
    n = len(l)
    for i, e in enumerate(l):
        if e == 1 and i < n-1 and l[i+1] == 0:
            l[i+1] = 1
            modif = True
        if e == 1 and i > 0 and l[i-1] == 0:
            l[i-1] = 1
            modif = True
    return modif

def propagar(l):
    while propagar_al_vecino(l):
        pass
    return l
```

Versión 2 (del Ejercicio 6.29): recorre la lista una vez de izquierda a derecha y otra de derecha a izquierda.

```python
def propagar_a_derecha(l):
    n = len(l)
    for i, e in enumerate(l):
        if e == 1 and i < n-1:
            if l[i+1] == 0:
                l[i+1] = 1
    return l

def propagar_a_izquierda(l):
    return propagar_a_derecha(l[::-1])[::-1]

def propagar(l):
    ld = propagar_a_derecha(l)
    lp = propagar_a_izquierda(ld)
    return lp
```

¿Cuántas operaciones hace cada versión, en el peor caso, para una lista de largo `n`? ¿Cuál es lineal y cuál es cuadrática? (Tené en cuenta que invertir una lista con `[::-1]` requiere una cantidad lineal de operaciones.)

### Secuencias binarias

Aquí, una **secuencia binaria** es una lista que contiene solo ceros y unos. Por ejemplo `s = [0, 1, 0, 0, 1]` es una secuencia binaria de longitud 5. La *primera* secuencia binaria de esa longitud es `[0, 0, 0, 0, 0]`, mientras que *la última* es `[1, 1, 1, 1, 1]`. Cada secuencia tiene una *siguiente* (salvo la última). No vamos a dar una definición precisa, pero esencialmente las secuencias pueden pensarse como representando números enteros en base dos y *la siguiente* secuencia es la que representa al siguiente número. Por convención, diremos que la secuencia siguiente de la última es la primera.

Ejemplos:
```
[0, 0, 0, 0, 0]   ->   [0, 0, 0, 0, 1]
[0, 0, 1, 1, 0]   ->   [0, 0, 1, 1, 1]
[0, 0, 1, 1, 1]   ->   [0, 1, 0, 0, 0]
[1, 1, 1, 1, 1]   ->   [0, 0, 0, 0, 0]
```

La función `incrementar(s)` calcula la secuencia siguiente de una secuencia dada:
```python
def incrementar(s):
    carry = 1
    n = len(s)

    for i in range(n-1, -1, -1):
        if s[i] == 1 and carry == 1:
            s[i] = 0
            carry = 1
        else:
            s[i] = s[i] + carry
            carry = 0
    return s
```

### Ejercicio 7.14: Complejidad de `incrementar()`
Si tomamos `n = len(s)` podemos tratar de medir la complejidad de la función `incrementar()` en términos de la longitud `n` de la secuencia. ¿Te parece que `incrementar()` es una función lineal, cuadrática, logarítmica o exponencial? ¿Por qué?

### Ejercicio 7.15: Un ejemplo más complejo
Por último, escribí una función `listar_secuencias(n)` que devuelva una lista con **todas** las secuencias binarias de longitud `n` comenzando con la primera (`[0]*n`) y usando en cada paso la función `incrementar()` definida más arriba. ¿Cuántas listas hay de longitud `n`? ¿Y de longitud `n+1`?

_Pista:_ `incrementar(s)` modifica la lista `s` que recibe y devuelve esa misma lista. Si agregás a tu resultado la lista que te devuelve `incrementar` sin copiarla, todas las posiciones del resultado van a ser *el mismo objeto* y vas a ver muchas veces la misma secuencia. Repasá cómo hacer copias de listas en la [Sección 5.4](../05_Listas/04_Objetos.md#copias-superficiales).

¿Podés correr `listar_secuencias(15)`? ¿Y `listar_secuencias(20)`? ¿Hasta cuánto llegás a correr en un tiempo razonable? 

¿Te parece que `listar_secuencias(n)` es una función lineal, cuadrática, logarítmica o exponencial en `n`? ¿Por qué?


[Contenidos](../Contenidos.md) \| [Anterior (4 Búsqueda binaria)](04_BusqBinaria.md) \| [Próximo (6 Gráficos de complejidad)](06_graficos_de_complejidad.md)


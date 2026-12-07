[Contenidos](../Contenidos.md) \| [Anterior (3 Módulos)](03_Modulos.md) \| [Próximo (5 Complejidad de algoritmos)](05_Complejidad.md)

# 7.4 Búsqueda binaria

En la [Sección 5.2](../05_Listas/02_IteradoresLista.md#búsqueda-lineal) vimos la búsqueda secuencial (o lineal) de un elemento en una lista.
Si la lista está previamente ordenada,
¿podemos encontrar una manera más eficiente de buscar elementos sobre ella?


## Búsqueda sobre listas ordenadas

Si la lista está ordenada, hay una modificación muy simple que podemos hacer sobre el algoritmo de búsqueda lineal: si estamos buscando el elemento `e` en una lista que está ordenada de menor a mayor, en cuanto encontremos algún elemento mayor a `e` podemos estar seguros de que `e` no está en la lista, por lo que no es necesario continuar recorriendo el resto.

### Ejercicio 7.10: Búsqueda lineal sobre listas ordenadas.

Modificá la función `busqueda_lineal(lista, e)`  de la [Sección 5.2](../05_Listas/02_IteradoresLista.md#búsqueda-lineal) para el caso de listas ordenadas, de forma que la función pare cuando encuentre un elemento mayor a `e`. Llamá a tu nueva función `busqueda_lineal_lordenada(lista, e)` y guardala en el archivo `busqueda_en_listas.py`.

En el peor caso, ¿cuál es nuestra nueva hipótesis sobre comportamiento del
algoritmo? ¿Es realmente más eficiente?

### Búsqueda binaria

¿Podemos hacer algo mejor? Trataremos de aprovechar el hecho de que la lista
está ordenada y vamos a hacer algo distinto: nuestro espacio de búsqueda se
irá achicando a segmentos cada vez menores de la lista original.
La idea es descartar segmentos de la lista donde el valor seguro que no puede
estar:

* Consideramos como segmento inicial de búsqueda a la lista completa.

* Analizamos el punto medio del segmento (el valor central); si es el valor
buscado, devolvemos el índice del punto medio.

* Si el valor central es mayor al buscado, podemos descartar el segmento
que está desde el punto medio hacia la derecha.

* Si el valor central es menor al buscado, podemos descartar el segmento
que está desde el punto medio hacia la izquierda.

* Una vez descartado el segmento que no nos interesa, volvemos a analizar
el segmento restante, de la misma forma.

* Si en algún momento el segmento a analizar tiene longitud 0
significa que el valor buscado no se encuentra en la lista.


Para señalar la porción del segmento que se está analizando a cada paso,
utilizaremos dos variables (`izq` y `der`) que
contienen la posición de inicio y la posición de fin del segmento que se
está considerando. De la misma manera usaremos la variable `medio`
para contener la posición del punto medio del segmento.

A continuación ilustramos qué pasa cuando se busca
el valor 18 en la lista `[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]`.

![Búsqueda Binaria](./bbin.png)

En cada paso, entre paréntesis, figura la comparación que llevó a descartar una parte del segmento. Atención: en el paso 4 la imagen dice `lista[9] >= 18`, pero la comparación que lleva a ese paso es `lista[10] > 18` (21 es mayor que 18, así que se descarta desde la posición 10 hacia la derecha). En el paso 4 queda un segmento de un solo elemento: como `lista[9]` vale 19, que es mayor que 18, también se descarta, el segmento queda vacío y la función devuelve -1, porque el valor buscado no está en la lista.



El siguiente fragmento de código muestra una implementación de
este algoritmo, incluyendo una instrucción de depuración (debug) con `print` para verificar su funcionamiento.

```python
def busqueda_binaria(lista, x, verbose=False):
    '''Búsqueda binaria
    Precondición: la lista está ordenada
    Devuelve -1 si x no está en lista;
    Devuelve p tal que lista[p] == x, si x está en lista
    '''
    if verbose:
        print('[DEBUG] izq |der |medio')
    izq = 0
    der = len(lista) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if verbose:
            print(f'[DEBUG] {izq:3d} |{der:>3d} |{medio:3d}')
        if lista[medio] == x:
            return medio        # elemento encontrado: termina la búsqueda
        elif lista[medio] > x:
            der = medio - 1     # descarto mitad derecha
        else:                   # lista[medio] < x
            izq = medio + 1     # descarto mitad izquierda
    return -1                   # el segmento quedó vacío: x no está en la lista
```

Fijate que, apenas encuentra el elemento, la función lo devuelve con `return medio` y termina. Si el ciclo termina porque el segmento quedó vacío (`izq > der`), el elemento no está en la lista y la función devuelve -1.


A continuación varias ejecuciones de prueba:

```python
>>> busqueda_binaria([1, 3, 5], 0, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 |  2 |  1
[DEBUG]   0 |  0 |  0
-1
>>> busqueda_binaria([1, 3, 5], 1, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 |  2 |  1
[DEBUG]   0 |  0 |  0
0
>>> busqueda_binaria([1, 3, 5], 2, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 |  2 |  1
[DEBUG]   0 |  0 |  0
-1
>>> busqueda_binaria([1, 3, 5], 3, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 |  2 |  1
1
>>> busqueda_binaria([1, 3, 5], 5, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 |  2 |  1
[DEBUG]   2 |  2 |  2
2
>>> busqueda_binaria([1, 3, 5], 6, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 |  2 |  1
[DEBUG]   2 |  2 |  2
-1
>>> busqueda_binaria([], 0, verbose=True)
[DEBUG] izq |der |medio
-1
>>> busqueda_binaria([1], 1, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 |  0 |  0
0
>>> busqueda_binaria([1], 3, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 |  0 |  0
-1
>>> busqueda_binaria([1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23], 18, verbose=True)
[DEBUG] izq |der |medio
[DEBUG]   0 | 11 |  5
[DEBUG]   6 | 11 |  8
[DEBUG]   9 | 11 | 10
[DEBUG]   9 |  9 |  9
-1
```

**Pregunta**: En la línea `medio = (izq + der) // 2` efectuamos la división usando el operador `//` en lugar de `/`. ¿Qué pasaría si usáramos `/`?
    
### ¿Cuántas comparaciones hace este programa?

Para responder esto pensemos en el peor caso, es decir, que se descartaron
varias veces partes del segmento hasta llegar a un segmento de un solo elemento, y
el valor buscado se encontró en este último paso o directamente no se encontraba en la lista.

En cada paso (cada vuelta del ciclo `while`) se compara el valor buscado con el elemento del medio del segmento. Si no es el buscado, se descarta ese elemento junto con una de las mitades. Por lo tanto, la cantidad de comparaciones con el valor buscado es igual a la cantidad de pasos. (Para simplificar contamos una comparación por paso, aunque en el código cada paso puede evaluar `==` y también `>`: eso a lo sumo duplica la cuenta y no cambia el razonamiento.)

Veamos el caso más sencillo para razonar, y supongamos que la longitud de la
lista es una potencia de 2, digamos que `len(lista)` es *2^k*:

1. Antes del primer paso, el segmento a tratar es de tamaño *2^k*.
2. Antes del segundo paso, el segmento a tratar es de tamaño *2^(k-1)* como máximo.
3. Antes del tercer paso, el segmento a tratar es de tamaño *2^(k-2)* como máximo.
...
4. Antes del paso *k+1*, el segmento a tratar es de tamaño *2^(k-k)=2^0=1* como máximo.

En el paso *k+1* se compara el valor buscado con ese único elemento: o es el buscado, o se descarta y el segmento queda vacío.
Por lo tanto este programa hace a lo sumo (en el peor caso) *k+1* comparaciones con el valor buscado cuando `len(lista)` es *2^k*.
Si despejamos *k* de la ecuación anterior, obtenemos *k = log2(len(lista))*: este programa
realiza aproximadamente `log2(len(lista))` comparaciones (a lo sumo una más).

Cuando `len(lista)` no es una potencia de 2 el razonamiento es menos
prolijo, pero también vale que este programa realiza aproximadamente
`log2(len(lista))` comparaciones.

### Comparación entre ambos métodos

Veamos un ejemplo para entender cuánto más eficiente es la búsqueda binaria.
Supongamos que tenemos una lista con un millón de elementos.

1. El algoritmo de búsqueda lineal hará, en el peor caso, un millón de comparaciones. Este caso se da si el elemento buscado no está en la lista o está en la última posición. Como se ve la cantidad de operaciones es proporcional al largo de la lista. Si el elemento buscado está en la lista el algoritmo realizará, en promedio, medio millón de comparaciones.
2. El algoritmo de búsqueda binaria hará como máximo *log2(n) + 1* comparaciones, con *n* igual a un millón. Como *log2(1000000)* es aproximadamente 19.93, ¡no hace más que 20 comparaciones!

*Conclusión*: Si una lista está previamente ordenada, podemos utilizar el
algoritmo de búsqueda binaria, cuyo comportamiento es proporcional al
*logaritmo* de la cantidad de elementos de la lista, y por lo tanto
muchísimo más eficiente que la búsqueda lineal, especialmente si la lista es larga.

### Ejercicio 7.11: Búsqueda binaria
Modificando la función `busqueda_binaria(lista, x)` adecuadamente, definí una función `donde_insertar(lista, x)` de forma que reciba una lista ordenada y un elemento y devuelva la posición de ese elemento en la lista (si se encuentra en la lista) o la posición donde se podría insertar el elemento para que la lista permanezca ordenada (si no está en la lista).

Por ejemplo: el elemento `3` podría insertarse en la posición 2 en la lista `[0,2,4,6]` para mantenerla ordenada. Por lo tanto, el llamado `donde_insertar([0,2,4,6], 3)` deberá devolver `2`, al igual que el llamado `donde_insertar([0,2,4,6], 4)`.

Guardá tu modificación en un archivo `bbin.py`.



[Contenidos](../Contenidos.md) \| [Anterior (3 Módulos)](03_Modulos.md) \| [Próximo (5 Complejidad de algoritmos)](05_Complejidad.md)


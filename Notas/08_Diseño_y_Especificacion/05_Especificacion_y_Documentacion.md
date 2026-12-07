[Contenidos](../Contenidos.md) \| [Anterior (4 Cuestiones de diseño)](04_Flexibilidad.md) \| [Próximo (6 Estilos de codeo)](06_Estilo.md)

# 8.5 Contratos, Especificación y Documentación

En esta unidad formalizamos algunos temas que ya mencionamos brevemente en las clases anteriores sobre la especificación y documentación de funciones. Dejamos [este video](https://youtu.be/cKVP5-Z4_RE) con una introducción breve a esta sección y la siguiente.

Trabajaremos informalmente con conceptos formales. Por ejemplo, trataremos de responder en algunos casos concretos: ¿qué condiciones debe cumplir una función al comenzar? ¿Qué condiciones se mantienen durante su ejecución? ¿Qué debemos garantizar cuando se termina de ejecutar? Y veremos algunas técnicas para tener en cuenta estas condiciones.

## Documentación

Comenzamos formalizando un poco más algunos conceptos relacionados con la documentación, cuál es su objetivo y las distintas formas de documentar.

###  Comentarios vs documentación

En Python tenemos dos convenciones diferentes para documentar nuestro código:
la *documentación* propiamente dicha (lo que ponemos entre `'` o
`'''` al principio de cada función o módulo se llama _docstring_), y los *comentarios* (`#`). En la mayoría de los lenguajes de programación hay convenciones similares. ¿Por qué tenemos dos formas diferentes de documentar?

La *documentación* tiene como objetivo explicar *qué* hace el código.
La documentación está dirigida a cualquier persona que desee utilizar la
función o módulo, para que pueda entender cómo usarla sin necesidad de leer el
código fuente. Esto es útil incluso cuando quien implementó la función es la
misma persona que la va a utilizar, ya que permite separar responsabilidades.

Los *comentarios* tienen como objetivo explicar *cómo* funciona el
código, y *por qué* se decidió implementarlo de esa manera. Los comentarios
están dirigidos a quien esté leyendo el código fuente.

Podemos ver la diferencia entre la documentación y los comentarios en la
función `elegir_codigo`:

```python
def elegir_codigo():
    '''Devuelve un código de 4 dígitos elegido al azar'''
    digitos = ('0','1','2','3','4','5','6','7','8','9')
    codigo = ""
    for i in range(4):
        candidato = random.choice(digitos)
        # Debemos asegurarnos de no repetir dígitos
        while candidato in codigo:
            candidato = random.choice(digitos)
        codigo = codigo + candidato
    return codigo
```

### ¿Por qué documentamos?

Muchas veces se plantea el siguiente interrogante: ¿Para qué repetir con
palabras lo que ya está estipulado en el código? La documentación es algo que
muy a menudo se deja *para después* por resultar tedioso y quizás aburrido en
el momento de escribir el código. Pero en ese *después*, está el _yo_ del futuro, u otra persona del futuro que quiere volver a usar el código y que agradecerá esas líneas que le evitarán varios dolores de cabeza.

Es muy frecuente que durante el desarrollo de un proyecto el código evolucione
con el tiempo. Si nos olvidamos de actualizar la documentación para reflejar
los cambios, entonces tendremos documentación de mala calidad, ya que posiblemente esté incompleta e incluso incorrecta.

Una buena documentación es componente esencial de cualquier proyecto exitoso (NumPy, matplotlib, etc. tienen buena documentación). Esto en parte se debe a que el código fuente transmite en detalle las operaciones individuales que componen un algoritmo o programa, pero no suele transmitir en forma transparente cosas como la *intención* del programa, el *diseño* de alto nivel, las *razones* por las que se decidió utilizar un algoritmo u otro, etc. También se pueden incluir ejemplos para [clarificar su uso](https://numpy.org/doc/stable/reference/generated/numpy.resize.html).

### Código autodocumentado

En teoría, si nuestro código pudiera transmitir en forma eficiente todos esos
conceptos, la documentación sería menos necesaria. De hecho, existe una técnica de programación llamada *código autodocumentado*, en la que la idea principal es elegir los nombres de funciones y variables de forma tal que la
documentación sea menos indispensable.

Tomemos como ejemplo el siguiente código:

```python
a = 9.81
b = 5
c = 0.5 * a * b**2
```

Leyendo esas tres líneas de código podemos razonar cuál será el valor final de
las variables `a`, `b` y `c`, pero no hay nada que nos indique qué representan
esas variables, o cuál es la intención del código. Una opción para mejorarlo sería utilizar comentarios para aclarar la intención:

```python
a = 9.81   # Aceleración de la gravedad (g), en m/s²
b = 5      # Tiempo en segundos
c = 0.5 * a * b**2  # Desplazamiento (en metros)
```

Otra opción, según la técnica de código autodocumentado, es simplemente asignar
nombres descriptivos a las variables:

```python
aceleracion_gravitacional = 9.81
tiempo_segundos = 5
desplazamiento_metros = 0.5 * aceleracion_gravitacional * tiempo_segundos ** 2
```

De esta manera logramos que la intención del código esté más clara, y que
se reduzca la necesidad de comentarios y documentación para comprenderlo.

La técnica de código autodocumentado presenta varias limitaciones. Entre ellas:

- Elegir buenos nombres es una tarea difícil, que requiere tener en cuenta cosas como: qué tan descriptivo es el nombre (cuanto más, mejor), la longitud del identificador (no debe ser excesivamente largo), el alcance del identificador (cuánto más grande, más descriptivo debe ser el nombre), y convenciones (`i` para índices, `c` para caracteres, etc).
- La documentación de todas formas termina siendo necesaria, ya que por muy bien que elijamos los nombres, muchas veces la única forma de explicar la intención del código y todos sus detalles es en lenguaje coloquial.
- En ciertos contextos sigue siendo deseable, o imprescindible, que quien quiera utilizar nuestra función o módulo pueda entender su funcionamiento sin necesidad de leer el código fuente.


### Un error común: la sobredocumentación

Si bien la ausencia de documentación suele ser perjudicial, el otro extremo
también lo es: la *sobredocumentación*. Después de todo, en la vida
diaria no necesitamos carteles que nos recuerden cosas como "esta es la
puerta", "este es el picaporte" y "empujar hacia abajo para abrir". De
la misma manera, podríamos decir que el siguiente código peca de ser sobredocumentado:

```python
def buscar_elemento(lista_de_numeros, numero):
    '''Esta función devuelve el índice (contando desde 0) en el que se
       encuentra el número `numero` en la lista `lista_de_numeros`.
       Si el elemento no está en la lista devuelve -1.
    '''
    # Recorremos todos los índices de la lista, desde 0 (inclusive) hasta N
    # (no inclusive)
    for indice in range(len(lista_de_numeros)):
        # Si el elemento en la posicion `indice` es el buscado
        if lista_de_numeros[indice] == numero:
            # Devolvemos el índice en el que está el elemento
            return indice
    # No lo encontramos, devolvemos -1
    return -1
```

Algunas cosas que podemos mejorar:

- En la firma de la función los nombres `buscar_elemento`, `lista_de_numeros` y `numero` se pueden simplificar a `indice`, `lista` y `elemento`. Cambiamos `lista_de_numeros` por `lista`, ya que la función puede recibir listas (de hecho, secuencias de cualquier tipo) con elementos de cualquier tipo, y no hay ninguna razón para limitarla a una lista de números.
- La variable interna `indice` también se puede simplificar: por convención podemos usar `i`.
- "Esta función" es redundante: cuando alguien lea la documentación ya va a saber que se trata de una función.
- "contando desde 0" es redundante: en Python siempre contamos desde 0.
- Los comentarios son excesivos: la función es suficientemente simple y cualquier persona que sepa programación básica podrá entender el algoritmo.


Corrigiendo todos estos detalles resulta:

```python
def indice(lista, elemento):
    '''Devuelve el índice en el que se encuentra el `elemento` en la `lista`,
       o -1 si no está.
    '''
    for i in range(len(lista)):
        if lista[i] == elemento:
            return i
    return -1
```

## Contratos

Cuando hablamos de **contratos** o *programación por contratos*, nos referimos a una forma de estipular tanto lo que nuestro código asume sobre los parámetros, como lo que devuelve. En los contratos se establecen compromisos que garantizan que si se cumplen los requisitos estipulados, la función devolverá cierto resultado. Es bueno que el contrato de una función esté incluido en su documentación.

Algunos ejemplos de cosas que deben ser estipuladas como parte del contrato son: cómo deben ser los parámetros recibidos, qué va a ser lo que se devuelve, y si la función provoca algún efecto secundario (como por ejemplo modificar alguno de los parámetros recibidos).

Las condiciones que se deben cumplir al momento de ejecutar el código o función se llaman *precondiciones*. Si se cumplen las precondiciones, el código se ejecutará de manera que al finalizar su ejecución el estado final de las variables y de valor de retorno, estarán caracterizados en una *poscondición*.

### Precondiciones

La precondición de una función debe cumplirse antes de ejecutarla para que se comporte correctamente: cómo deben ser los parámetros que recibe, cómo debe ser el estado global, etc. Si no se cumplen, no hay garantías del funcionamiento del código (podría colgarse, o dar error, o peor aún dar resultados erróneos).

Por ejemplo, en una función que realiza la división entre dos números, la precondición debe decir que ambos parámetros deben ser números, y que el divisor debe ser distinto de 0.

Si incluimos las precondiciones como parte de la documentación, en el cuerpo de la función podremos asumir que son ciertas, y no será necesario escribir código para lidiar con los casos en los que no se cumplan.

### Poscondiciones

La poscondición caracterizará cómo será el valor de retorno y cómo se modificarán las variables de entrada (en caso de que corresponda) al finalizar la ejecución siempre asumiendo que se cumplió la precondición al inicio.

En el ejemplo anterior, la función división nos garantiza que si se satisface la precondición, la función devolverá un número y éste será el cociente solicitado.

### El qué, no el cómo

Notar que al especificar un problema con pre y poscondición estamos definiendo qué es lo que debe suceder. En ningún momento decimos cómo es que esto sucede. Para una misma especificación podemos definir varias funciones que cumplan el contrato, y cada una puede resolverlo a su manera.

Por ejemplo, volviendo a los ejemplos que trabajamos antes, mirá la documentación del `csv.reader`. Deberías notar que la precondición dice que el primer parámetro debe ser un iterable y no un archivo específicamente.


### Especificar para otra persona (o para una IA)

Una especificación no sirve solo para documentar tu código: también es la forma de pedirle a otra persona que programe algo. Y lo mismo pasa cuando le pedís algo a una herramienta de inteligencia artificial: un *prompt* es, en el fondo, una especificación escrita en lenguaje natural.

Pensá en este pedido:

> Escribí una función que busque un número en una lista.

Parece claro, pero deja abiertas muchas preguntas: ¿la lista está ordenada? ¿Qué devuelve la función: la posición, `True` o `False`? ¿Qué pasa si el número no está? ¿Y si aparece más de una vez? ¿Y si la lista está vacía? Quien reciba este pedido, sea una persona o una IA, va a tener que adivinar las respuestas, y probablemente elija algo distinto de lo que tenías en mente. Una IA, además, no te va a avisar que adivinó: te va a devolver código que parece correcto.

Comparalo con este otro:

> Escribí una función de Python `buscar(lista, x)`.
> Precondición: `lista` es una lista de números ordenada de menor a mayor, posiblemente vacía.
> Poscondición: devuelve la posición de la primera aparición de `x` en `lista`, o `-1` si `x` no está. No modifica `lista`.
> Ejemplos: `buscar([1, 3, 3, 7], 3)` devuelve `1`; `buscar([1, 3, 7], 4)` devuelve `-1`; `buscar([], 4)` devuelve `-1`.

El segundo pedido es más largo, pero no deja nada librado al azar: dice qué recibe la función, qué devuelve y qué pasa en los casos borde. Son exactamente los ingredientes de un contrato. Los ejemplos ayudan mucho, porque son casos de prueba que cualquiera puede usar para verificar el resultado.

Algunas ideas para escribir un buen pedido, sea para una persona o para una IA:

* Nombrá la función y sus parámetros, y decí de qué tipo son.
* Escribí la precondición: qué se puede suponer de los datos de entrada.
* Escribí la poscondición: qué se devuelve y si se modifica algo.
* Agregá ejemplos, incluyendo los casos borde (lista vacía, elemento ausente, elementos repetidos).
* Decí el qué, no el cómo, salvo que el cómo te importe (por ejemplo, "usá búsqueda binaria").

Y algo igual de importante: cuando recibas el resultado, *verificalo*. Correlo con tus ejemplos y pensá si cumple el contrato. Que un código se vea prolijo no significa que sea correcto.

En esta materia no está permitido pedirle a una IA que resuelva los ejercicios (ver el [código de honor](../Codigo.md#uso-de-inteligencia-artificial)). Pero aprender a especificar te va a servir siempre: para trabajar en equipo, para documentar tu código y, más adelante, para usar bien estas herramientas. Lo vas a practicar en el [Ejercicio 8.12](#ejercicio-812-del-pedido-vago-a-la-especificación).

### Aseveraciones

Retomamos acá el concepto de aseveración que introdujimos en la [Sección 5.1](../05_Listas/01_Debugger.md#aseveraciones-assert). Tanto las precondiciones como las poscondiciones pueden pensarse como *aseveraciones* (en inglés *assertions*). Es decir, afirmaciones realizadas en un momento particular de la ejecución sobre el estado computacional. Si una aseveración llegara a ser falsa, se levanta una excepción interrumpiendo la normal ejecución del programa.

En algunos casos puede ser útil incorporar estas afirmaciones desde el código, y para eso podemos utilizar la instrucción `assert`. Esta instrucción recibe una condición a verificar (o sea, una expresión booleana). Si la condición es `True`, la instrucción no hace nada; en caso contrario se produce un error.

```python
>>> assert True
>>> assert False
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AssertionError
```

Opcionalmente, la instrucción `assert` puede recibir un mensaje de error que se mostrará en caso de que la condición no se cumpla.

```python
>>> x = 0
>>> assert x != 0, 'El divisor no puede ser 0'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AssertionError: El divisor no puede ser 0
```

**Atención:**
Es importante tener en cuenta que `assert` está pensado para ser usado en la etapa de desarrollo. Un programa terminado nunca debería dejar de funcionar por este tipo de errores.

### Ejemplos

Usando los ejemplos anteriores, la función `division` nos quedaría de la siguiente forma:

```python
def division(dividendo, divisor):
    '''Cálculo de la división

    Pre: Recibe dos números, divisor debe ser distinto de 0.
    Pos: Devuelve un número real, con el cociente de ambos.
    '''
    assert divisor != 0, 'El divisor no puede ser 0'
    return dividendo / divisor
```
o directamente

```python
def division(dividendo, divisor):
    '''Cálculo de la división

    Pre: Recibe dos números, divisor debe ser distinto de 0.
    Pos: Devuelve un número real, con el cociente de ambos.
    '''
    return dividendo / divisor
```

Es interesante discutir un poco en detalle este ejemplo. La función *asume* que el divisor es no nulo. Esto tiene sentido, ya que no podemos dividir por cero. Podríamos atrapar el error y, si nos pasan un divisor nulo, devolver por ejemplo *cero*. De esta forma evitamos que se termine el programa. Pero ¿tiene sentido esto? ¿Nos ahorra un problema o nos genera un nuevo problema? No es una buena práctica atrapar errores que no sabemos manejar. Que `1/0` devuelva cero en principio **no es correcto**. Como ya mencionamos en la [Sección 8.2](../08_Diseño_y_Especificacion/02_Excepciones.md#buenas-prácticas-al-administrar-excepciones), es mejor que los errores generen excepciones ruidosamente y no atraparlas si no sabemos exactamente cómo manejarlas.

Veamos otro ejemplo, tal vez más interesante. Consideremos una función `sumar_enteros(desde, hasta)` que implementa la sumatoria de todos los enteros entre `desde` y `hasta`:

$$\sum_{i=\mathrm{desde}}^{\mathrm{hasta}} i = \mathrm{desde} + (\mathrm{desde}+1) + \cdots + \mathrm{hasta}$$

En este caso, analizando los parámetros que recibirá la función, podemos definir la precondición para indicar lo que éstos deberán cumplir.

La función `sumar_enteros` tomará un valor `desde` y un valor `hasta`.
Es decir que recibe dos parámetros.

```python
def sumar_enteros(desde, hasta):
```

Tanto `desde` como `hasta` deben ser números enteros, y dependiendo de la implementación a realizar o de los requisitos con los que nos enfrentamos al escribir la precondición puede ser necesario exigir que `hasta` sea mayor o igual a `desde`.

La declaración de la función, incluyendo documentación, precondición y poscondición queda de la siguiente manera.

```python
def sumar_enteros(desde, hasta):
    '''Calcula la sumatoria de los números entre desde y hasta.
       Si hasta < desde, entonces devuelve cero.

    Pre: desde y hasta son números enteros
    Pos: Se devuelve el valor de sumar todos los números del intervalo
        [desde, hasta]. Si el intervalo es vacío se devuelve 0
    '''
```

Prestá atención a que tanto la pre como la pos no dicen cómo hace la función para resolver el problema, sino que caracterizan el resultado. La implementación (o código) serán el cómo. En este caso puede ser con un ciclo que emule los pasos de dichas sumas, podría utilizarse una fórmula cerrada que calcule el valor sin utilizar un ciclo, entre otras opciones. Lo importante es ver que a fines de la especificación, esto no importa.

En definitiva, la estipulación de pre y poscondiciones dentro de la documentación de las funciones es una forma de definir claramente el comportamiento del código. Son, en efecto, un *contrato* entre el código invocante (el que llama a la función) y el código invocado (o función).


### Ejercicio 8.9: Sumas
En este ejercicio vas a realizar dos implementaciones correspondientes a la función `sumar_enteros` definida recién. 

1. En la primera implementación te pedimos que uses un ciclo.
2. En la segunda te pedimos que lo hagas sin ciclos: implementá la función de manera que trabaje en tiempo constante (es decir, usando una cantidad de operaciones que no depende de las entradas a la función).

_Ayuda: Estas sumas se pueden escribir como diferencia de dos [números triangulares](https://es.wikipedia.org/wiki/N%C3%BAmero_triangular)._


##  Invariantes de ciclo

Los invariantes se refieren a estados o situaciones que no cambian dentro de un contexto dado. Hay diferentes tipos de invariantes. A continuación veremos los invariantes de ciclo, que nos ayudan a llegar desde las precondiciones hasta las poscondiciones.

Un _invariante_ de ciclo es esencialmente una aseveración que debe ser verdadera antes de entrar al ciclo y al final de cada iteración (y, por lo tanto, también al salir del ciclo). Pensar en términos de invariantes de ciclo nos ayuda a reflexionar y comprender mejor qué es lo que debe realizar nuestro código y nos ayuda a desarrollarlo.

Veamos un ejemplo: supongamos que analizamos un ciclo que busca el máximo en una lista no necesariamente ordenada. La precondición es que la lista contiene elementos comparables entre sí, y la poscondición es que se devuelve el elemento máximo de la lista. Por convención, diremos que el máximo de una lista vacía es menos infinito; así la función también tiene sentido si la lista está vacía.

```python
import math

def maximo(lista):
    '''
    Pre: La lista contiene elementos comparables entre sí y con math.inf
    Pos: La función devuelve el elemento máximo de la lista
         (o -math.inf si la lista está vacía).
    '''

    max_elem = -math.inf
    for elemento in lista:
        if elemento > max_elem:
            max_elem = elemento
    return max_elem
```


En este caso, el invariante del ciclo es la siguiente afirmación: "`max_elem` contiene el valor máximo de la porción de lista analizada", es decir, de los elementos ya recorridos.

**Demostración (técnica) de que se mantiene verdadero este invariante:** Veamos que este invariante se mantiene verdadero a lo largo de las iteraciones. Es evidente que es verdadero antes de entrar al ciclo, ya que no se analizó ningún elemento, por lo que se considera que la lista analizada es vacía y, como se dijo antes, por convención, el máximo es menos infinito.

Ahora procedemos por inducción en la cantidad de iteraciones: supongamos que después de `i` iteraciones (`i >= 0`) el invariante se mantuvo verdadero y que entramos en la iteración `i+1`. Entonces, la variable `max_elem` vale el máximo de la lista entre la posición `0` y la posición `i-1`, es decir, de los primeros `i` elementos (o menos infinito si `i == 0`, cuando todavía no analizamos ningún elemento). En la iteración `i+1` analizamos el elemento `lista[i]`: si es mayor que `max_elem` redefinimos esta variable. Así, al final de la iteración `i+1`, `max_elem` es el máximo entre las posiciones `0` e `i`, es decir, de los primeros `i+1` elementos de la lista: el invariante se mantiene verdadero.

Concluimos, por inducción, que el invariante se mantiene verdadero a lo largo de todas las iteraciones.
**Fin de la demo**

Este caso es relativamente sencillo, pero nos permite concluir que, al terminar las iteraciones, la variable `max_elem` toma como valor el máximo de toda la lista (volvé a leer el invariante, considerando el caso en que ya se hizo la última iteración), que es lo que afirma la poscondición. Es decir, nos permite demostrar matemáticamente que el algoritmo hace lo que decimos que hace.

Además, nos permite ver cómo lo hace: lo hace asegurándose que al ir recorriendo la lista se guarda el máximo hasta ese momento.

En conclusión: los invariantes de ciclo son fundamentales para poder demostrar formalmente que un algoritmo hace lo que decimos que hace. Pero incluso si no estamos buscando una demostración formal de la correctitud de nuestro algoritmo, el concepto de invariante es útil para entender cómo funciona un algoritmo y encontrar posibles errores.

Los invariantes, además, son útiles a la hora de determinar las condiciones iniciales de un algoritmo, ya que también deben cumplirse antes de entrar al ciclo. Por ejemplo, consideremos el algoritmo para obtener la potencia `n` de un número.

```python
def potencia(base, exp):
    'Calcula la potencia exp del número base, con exp entero mayor o igual que 0.'
    resultado = 1
    for i in range(exp):
        resultado *= base
    return resultado
```

En este caso, el invariante del ciclo es que, después de `j` iteraciones, la variable `resultado` vale `base ** j` (al final de la iteración con índice `i`, vale `base ** (i + 1)`). Teniendo en cuenta esta condición, es fácil ver que `resultado` debe comenzar el ciclo con un valor de 1, ya que antes de entrar al ciclo se hicieron cero iteraciones y ese es el valor de `base ** 0`.

De la misma manera, si la operación que se quiere realizar es sumar todos los
elementos de una lista, el invariante será que una variable `suma` contenga la suma de todos los elementos ya recorridos. Antes de empezar a recorrer la lista, según lo expresado en este invariante, esta `suma` debe ser 0 ya que no recorrió ningún elemento.

```python
def suma(lista):
    'Devuelve la suma de todos los elementos de la lista.'
    suma = 0
    for elemento in lista:
        suma += elemento
    return suma
```

En resumen, el concepto de invariante de ciclo es una herramienta que nos permite comprender (explicitar) mejor cómo funciona un algoritmo. Resulta fundamental en la teoría de algoritmos, donde es necesario para *demostrar* que un algoritmo es correcto, es decir, que realiza la tarea descripta por la pre y la poscondición.

Para demostrar que un algoritmo termina (y no se cuelga) el invariante no alcanza: hay que mostrar además que alguna cantidad entera disminuye en cada iteración y no puede disminuir para siempre. En un `for` sobre una lista esto es inmediato: en cada iteración disminuye la cantidad de elementos que falta recorrer. En un `while` hay que pensarlo; por ejemplo, en la búsqueda binaria de la [Sección 7.4](../07_Organizacion/04_BusqBinaria.md#búsqueda-binaria) el largo del segmento, `der - izq + 1`, disminuye en cada vuelta en la que no se encontró el elemento, y cuando llega a cero el ciclo termina.

### Ejercicio 8.10: Invariante en sumas
En el [Ejercicio 8.9](../08_Diseño_y_Especificacion/05_Especificacion_y_Documentacion.md#ejercicio-89-sumas), escribiste una función `sumar_enteros(desde, hasta)` que utiliza un ciclo. ¿Cuál es el invariante de este ciclo?

## Parámetros mutables e inmutables

Las funciones reciben parámetros que pueden ser mutables o inmutables.

Si dentro del cuerpo de la función se modifica uno de estos parámetros para que *referencie* a otro valor, este cambio no se verá reflejado fuera de la función. Si, en cambio, se modifica el *contenido* de alguno de los parámetros mutables, este cambio *sí* se verá reflejado fuera de la función.

A continuación vemos un ejemplo en el cual se asigna la variable recibida a un nuevo valor. Esa asignación sólo tiene efecto dentro de la función.

```python
>>> def no_cambia_lista(lista):
...     lista = [0, 1, 2, 3]
...     print('Dentro de la funcion lista =', lista)
...
>>> lista = [10, 20, 30, 40]
>>> no_cambia_lista(lista)
Dentro de la funcion lista = [0, 1, 2, 3]
>>> lista
[10, 20, 30, 40]
```

A continuación un ejemplo en el cual se modifica la variable recibida. En este caso, los cambios realizados tienen efecto tanto dentro como fuera de la función.

```python
>>> def cambia_lista(lista):
...     for i in range(len(lista)):
...         lista[i] = lista[i] ** 3
...
>>> lista = [1, 2, 3, 4]
>>> cambia_lista(lista)
>>> lista
[1, 8, 27, 64]
```

**Atención:** Salvo que sea explícitamente aclarado, una función no debe modificar los valores de sus parámetros. En el caso en que por una decisión de diseño o especificación se modifiquen los parámetros mutables recibidos, esto debe estar claramente documentado como parte de las poscondiciones.

## Repaso

Dejamos un par de videos. En el [primer video](https://youtu.be/k-QC8WAmWr0) discutimos brevemente la importancia de establecer contratos y explicamos cómo estos y los invariantes pueden ayudarnos a _demostrar matemáticamente_ que una función hace lo que creemos que hace. En el [segundo video](https://youtu.be/uRgd9y0QNpM) damos algunos ejemplos de invariantes de ciclos discutidos paso a paso y hablamos de pre y poscondiciones.


## Resumen 

- El **contrato** de una función especifica qué condiciones se deben cumplir para que la función pueda ser invocada (**precondición**), y qué condiciones se garantiza que serán válidas cuando la función termine su ejecución (**poscondición**).
- La **documentación** tiene como objetivo explicar *qué* hace el código, y está dirigida a quien desee utilizar la función o módulo.
- Es una buena práctica incluir el contrato en la documentación.
- Un buen pedido a otra persona o a una IA (un *prompt*) tiene los mismos ingredientes que un contrato: qué recibe, qué devuelve, qué casos borde importan y ejemplos para verificar el resultado.
- Si una función modifica un valor mutable que recibe por parámetro, eso debe estar explícitamente aclarado en su documentación.
- Los **comentarios** tienen como objetivo explicar *cómo* funciona el código y *por qué* se decidió implementarlo de esa manera, y están dirigidos a quien esté leyendo el código fuente.
- Los **invariantes de ciclo** son las condiciones que deben cumplirse antes de entrar al ciclo y al final de cada iteración.


## Ejercicios

### Ejercicio 8.11: Funciones y documentación
Para cada una de las siguientes funciones:
* Pensá cuál es el contrato de la función.
* Agregale la documentación adecuada.
* Comentá el código si te parece que aporta.
* Detectá si hay invariantes de ciclo y comentalo al final de la función

Guardá estos códigos con tus modificaciones en el archivo `documentacion.py`.

```python
def valor_absoluto(n):
    if n >= 0:
        return n
    else:
        return -n
```

```python
def suma_pares(l):
    res = 0
    for e in l:
        if e % 2 == 0:
            res += e
        else:
            res += 0

    return res
```

```python
def veces(a, b):
    res = 0
    nb = b
    while nb != 0:
        #print(nb * a + res)
        res += a
        nb -= 1
    return res
```

```python
def collatz(n):
    res = 1

    while n != 1:
        if n % 2 == 0:
            n = n//2
        else:
            n = 3 * n + 1
        res += 1

    return res
```

### Ejercicio 8.12: Del pedido vago a la especificación
1. Pensá en la función `donde_insertar(lista, x)` del [Ejercicio 7.11](../07_Organizacion/04_BusqBinaria.md#ejercicio-711-búsqueda-binaria). Escribí un pedido vago para esa función, en el estilo de "Escribí una función que busque un número en una lista", y anotá al menos cinco preguntas que deja abiertas.
2. Escribí ahora el pedido completo, como si le encargaras la función a otra persona que no leyó el enunciado del 7.11: nombre y parámetros, precondición, poscondición y al menos cinco ejemplos con su resultado esperado. Incluí casos borde: lista vacía, `x` menor que todos los elementos, `x` mayor que todos y `x` presente en la lista.
3. Corré tu `donde_insertar` del archivo `bbin.py` con cada uno de tus ejemplos. ¿Cumple tu especificación en todos los casos? Si encontrás uno que no, decidí si lo que hay que corregir es el código o la especificación.

Guardá los pedidos de los puntos 1 y 2, con las preguntas, en un archivo `pedido.txt`.

Si querés, podés mostrarle tu pedido al tutor de la materia y preguntarle *solo* qué casos borde te faltan, sin pedirle código.

[Contenidos](../Contenidos.md) \| [Anterior (4 Cuestiones de diseño)](04_Flexibilidad.md) \| [Próximo (6 Estilos de codeo)](06_Estilo.md)


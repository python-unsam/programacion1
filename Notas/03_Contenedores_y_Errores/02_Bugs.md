[Contenidos](../Contenidos.md) \| [Anterior (1 Contenedores)](01_Contenedores.md) \| [Próximo (3 Llamados desde consola)](03_Llamados_desde_cmd.md)

# 3.2 Errores

En esta sección hablamos sobre errores. Acá hay un [video](https://youtu.be/1nTWUPopXrI) sobre este tema.

## Tres tipos de errores:

Programando nos podemos encontrar con tres tipos de errores.

Los *errores sintácticos* son los que se dan cuando escribimos incorrectamente. Por ejemplo si queremos escribir `x = (a + b) * c` pero en vez de eso escribimos `x = (a + b] * c`, el programa no va a correr.

Un segundo tipo de error lo forman los errores *en tiempo de ejecución*, que se dan cuando el programa empieza a ejecutarse pero se produce un error durante su ejecución. Por ejemplo si le pedimos a quien usa el programa que ingrese su edad esperando un número entero e ingresa "veintiséis años", es probable que el programa dé un error. Si leemos un archivo CSV y una fila tiene datos faltantes, el programa puede dar un error. Este tipo de errores en Python generan _excepciones_ que, como vamos a ver en la Unidad 8, pueden atraparse y administrarse adecuadamente.

El tercer tipo de error es el más difícil de encontrar y de entender. Son los *errores semánticos*, que se dan cuando el programa no hace lo que está diseñado para hacer. Tienen que ver con el sentido de las instrucciones. En estos casos el programa se ejecuta pero da un resultado incorrecto o inesperado. En general, la mejor forma de encontrar estos errores es correr paso a paso el código que genera un resultado inesperado, tratando de entender dónde está la falla, usando el debugger. Veremos cómo usar el debugger en la Unidad 5; por ahora trabajaremos de forma un poco más primitiva.

## Debuggear a mano

Los errores (o bugs) son difíciles de rastrear y resolver. Especialmente aquellos errores que no resultan en un mensaje de error por parte del intérprete, sino que resultan en que el programa no pueda continuar o dé un resultado inesperado. Si tu programa corre, pero no da el resultado que esperás, o _se cuelga_ y no entendés por qué, existen herramientas concretas que te ayudan a buscar el origen del problema. A continuación veremos algunas metodologías específicas (aunque un poco primitivas) que permiten rastrear el origen del problema.

### ¿Qué dice un traceback?
Si el intérprete te da un mensaje de error, estás en el caso más fácil. Lo primero que podés hacer es intentar entender la causa del error usando como punto de partida el "traceback":

```bash
python3 blah.py
Traceback (most recent call last):
  File "blah.py", line 13, in <module>
    foo()
    ~~~^^
  File "blah.py", line 10, in foo
    bar()
    ~~~^^
  File "blah.py", line 7, in bar
    spam()
    ~~~~^^
  File "blah.py", line 4, in spam
    x.append(3)
    ^^^^^^^^
AttributeError: 'int' object has no attribute 'append'
```
La última línea dice algo así como "el objeto `int` no tiene un atributo `append` "- lo cual es obvio, pero ¿cómo llegamos ahí?

La última línea es el motivo concreto del error.

Las versiones recientes de Python, además, marcan con `~` y `^` la parte exacta de cada línea que está involucrada en el error.

Las líneas anteriores te dicen el camino que siguió el programa hasta llegar al error. En este caso: el error ocurrió en `x.append(3)` en la línea 4, dentro de la función `spam` del módulo `"blah.py"`, que fue llamado por la función `bar` en la línea 7 del mismo archivo, que fue llamada por... y así siguiendo. 
En este caso en particular, la pregunta es: es  `x` efectivamente un objeto que implementa el método `.append()` ?  Hay que revisar el programa.

Sin embargo a veces el traceback no proporciona suficiente información (por ejemplo, no sabemos el valor de cada parámetro usado en las llamadas).

Una posibilidad que a veces da resultado es copiar el traceback en Google. Si estás usando una biblioteca de funciones que mucha gente usa (como `numpy` o `math`) es muy probable que alguien se haya encontrado antes con el mismo problema que vos, y alguien más le haya explicado qué lo causa, o cómo evitarlo. Podés aprender mucho con esas búsquedas, y en muchos casos tu programa está cometiendo el mismo error.

### Usá el modo [REPL](https://es.wikipedia.org/wiki/REPL) de Python

Si usás Python desde la línea de comandos, podés usarlo pasándole un `-i` como parámetro antes del script a ejecutar. Cuando el intérprete de Python termine de ejecutar el script se va a quedar en modo interactivo (en lugar de volver al sistema operativo). Podés averiguar en qué estado quedó el sistema. 

```bash
python3 -i blah.py
Traceback (most recent call last):
  File "blah.py", line 13, in <module>
    foo()
    ~~~^^
  File "blah.py", line 10, in foo
    bar()
    ~~~^^
  File "blah.py", line 7, in bar
    spam()
    ~~~~^^
  File "blah.py", line 4, in spam
    x.append(3)
    ^^^^^^^^
AttributeError: 'int' object has no attribute 'append'
>>> print(repr(x))
```

Este *parámetro* (el `-i`, que ya usamos antes) preserva el estado del intérprete al finalizar el script y te permite interrogarlo sobre el estado de las variables y obtener información que de otro modo perderías. En el ejemplo de recién interesa saber qué es `x` y cómo llegó a ese estado. Si estás usando un IDE esta posibilidad de interacción suele ocurrir naturalmente.

### Debuggear con `print`

`print()` es una forma rápida y sencilla de permitir que el programa se ejecute (casi) normalmente mientras te da información del estado de las variables. Si elegís bien las variables que mostrar, es probable que digas "¡¡Ajá!!".

*Sugerencia: es conveniente usar `repr()` para imprimir las variables*

```python
def spam(x):
    print('DEBUG:', repr(x))
    ...
```

`repr()` te muestra una representación técnicamente más precisa del valor de una variable, y no la representación *bonita* que solemos ver.

```python
>>> from decimal import Decimal
>>> x = Decimal('3.4')
# SIN `repr`
>>> print(x)
3.4
# CON `repr`
>>> print(repr(x))
Decimal('3.4')
>>>
```

### Debuggear con lápiz y papel

Muchas veces *asumimos* que el intérprete está haciendo algo. Si agarrás un lápiz y un papel y _hacés de intérprete_ anotando el estado de cada variable y siguiendo las instrucciones del programa paso a paso, es posible que entiendas que las cosas no son como creías.

Estas alternativas son útiles pero un poco primitivas. La mejor forma de debuggear un programa en Python es usar el debugger.

### Diseñar casos de prueba

Es más común cometer errores en ciertas estructuras de un programa que en otras: referirse a posiciones de una lista que no existen, pedir elementos de un diccionario usando una clave equivocada y devolver el resultado de una función en un tipo de datos equivocado son errores relativamente comunes.

Algunos de estos errores _no_ resultan en excepciones, ni mensajes de error por parte del intérprete sino simplemente en resultados no esperados reportados por tu script.

Un método útil para detectar errores de este tipo es diseñar "casos de prueba": conjuntos de datos de entrada cuya salida es conocida, que podés usar para tratar de poner en evidencia errores de escritura. *Cuidado:* pasar airosamente un caso de prueba no verifica que tu programa funcione bien. Sólo dice que no pudiste detectar un error en su lógica. El diseño de casos de prueba es un arte en sí mismo. Ejercitar en esa técnica desde temprano puede serte muy útil.

Verás algunos ejemplos de casos de prueba más abajo, en los ejercicios.

## Ejercicios:

En los siguientes ejercicios te proponemos que uses las técnicas que mencionamos arriba para resolver los problemas que aparecen a continuación.
Determiná los errores de los siguientes códigos y corregilos en un archivo `solucion_de_errores.py` comentando brevemente los errores. ¿Qué tipo de errores tiene cada uno?

En el archivo `solucion_de_errores.py` separá las correcciones de los distintos códigos con una línea que contenga solamente los símbolos `#%%` seguido de una o varias líneas comentadas indicando el ejercicio y el problema que tenía. Al terminar, debería verse así tu archivo:

```python
#solucion_de_errores.py
#Ejercicios de errores en el código
#%%
#Ejercicio 3.5. Función tiene_a()
#Comentario: El error era de TAL tipo y estaba ubicado en TAL lugar.
#    Lo corregí cambiando esto por aquello.
#    A continuación va el código corregido
...
...

#%%
#Ejercicio 3.6. Función tiene_a(), nuevamente
#Comentario: El error era de TAL tipo y estaba ubicado en TAL lugar.
...
...

#%%
#Ejercicio 3.7. Función tiene_uno()
#Comentario: El error era de TAL tipo y estaba ubicado en TAL lugar.
...
...
...
```


### Ejercicio 3.5: Semántica
¿Anda bien en todos los casos de prueba?
```python
def tiene_a(expresion):
    n = len(expresion)
    i = 0
    while i<n:
        if expresion[i] == 'a':
            return True
        else:
            return False
        i += 1

tiene_a('UNSAM 2020')
tiene_a('abracadabra')
tiene_a('La novela 1984 de George Orwell')
```

### Ejercicio 3.6: Sintaxis
¿Anda bien en todos los casos de prueba?
```python
def tiene_a(expresion)
    n = len(expresion)
    i = 0
    while i<n
        if expresion[i] = 'a'
            return True
        i += 1
    return Falso

tiene_a('UNSAM 2020')
tiene_a('La novela 1984 de George Orwell')
```

### Ejercicio 3.7: Tipos
¿Anda bien en todos los casos de prueba?
```python
def tiene_uno(expresion):
    n = len(expresion)
    i = 0
    tiene = False
    while (i<n) and not tiene:
        if expresion[i] == '1':
            tiene = True
        i += 1
    return tiene


tiene_uno('UNSAM 2020')
tiene_uno('La novela 1984 de George Orwell')
tiene_uno(1984)
```

### Ejercicio 3.8: Alcances
La siguiente suma no da lo que debería:
```python
def suma(a,b):
    c = a + b

a = 2
b = 3
c = suma(a,b)
print(f"La suma da {a} + {b} = {c}")
```

### Ejercicio 3.9: Pisando memoria
El siguiente ejemplo usa el dataset de la clase anterior, pero no lo imprime como corresponde, ¿podés determinar por qué y explicarlo brevemente en la versión corregida?

Te dejamos un [video](https://youtu.be/xb3IG44SP08) sobre este ejemplo.

```python
import csv
from pprint import pprint

def leer_camion(nombre_archivo):
    camion=[]
    registro={}
    with open(nombre_archivo,"rt") as f:
        filas = csv.reader(f)
        encabezado = next(filas)
        for fila in filas:
            registro[encabezado[0]] = fila[0]
            registro[encabezado[1]] = int(fila[1])
            registro[encabezado[2]] = float(fila[2])
            camion.append(registro)
    return camion

camion = leer_camion('../Data/camion.csv')
pprint(camion)
```

_Ayuda: Primero tratá de pensarlo, pero si este último se te hace muy difícil, podés mirar un poco de la teoría relacionada con esto más adelante, en la Unidad 5 ([Sección 5.4](../05_Listas/04_Objetos.md#ejemplo-de-asignación))._



[Contenidos](../Contenidos.md) \| [Anterior (1 Contenedores)](01_Contenedores.md) \| [Próximo (3 Llamados desde consola)](03_Llamados_desde_cmd.md)


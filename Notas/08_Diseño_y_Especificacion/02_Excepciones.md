[Contenidos](../Contenidos.md) \| [Anterior (1 Repaso de temas pasados)](01_Repaso.md) \| [Próximo (3 El módulo principal)](03_Modulo_principal.md)

# 8.2 Control de errores

Ya viste muchas veces que, cuando algo sale mal durante la ejecución, Python genera una *excepción*: el programa se detiene y muestra un traceback. Hasta ahora, para evitarlo, verificábamos los datos con un `if` antes de usarlos, como con las filas incompletas de `missing.csv` en el [Ejercicio 2.8](../02_Estructuras_y_Funciones/04_Funciones.md#ejercicio-28-datos-faltantes). En esta sección vemos la otra estrategia: dejar que la excepción ocurra, *atraparla* y decidir qué hacer. También vamos a ver cómo generar excepciones desde nuestro propio código.
Dejamos [este video](https://youtu.be/1yX-uFioZ8w) con una introducción breve a esta sección.

### Formas en que los programas fallan

Python no hace ningún control ni validación sobre los tipos de los argumentos que las funciones reciben ni los valores de estos argumentos. Las funciones trabajarán sobre todo dato que sea compatible con las instrucciones dentro de la función. 

```python
def add(x, y):
    return x + y

add(3, 4)               # 7
add('Hola', 'mundo')    # 'Holamundo'
add('3', '4')           # '34'
```

Si existen errores en una función, serán evidentes durante la ejecución de la función (en forma de una excepción).

```python
def add(x, y):
    return x + y

>>> add(3, '4')
Traceback (most recent call last):
...
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>>
```

Python acusa los errores en inglés. El error acusado acá puede traducirse como:
```
Recapitulando (llamada más reciente al final)
...
Error de tipo de datos: operandos de tipo incompatible para +: 'int' y 'str'.
```

Es decir: la función intentó aplicar el operador + (suma) a dos argumentos de tipos distintos (entero y cadena) y no supo hacerlo. Por eso levantó una excepción. 

### Excepciones

Las excepciones son la forma en que Python señala errores en tiempo de ejecución. Cuando una función no puede hacer lo que se le pide, *levanta* (en inglés, *raise*) una excepción. Si nadie la atrapa, el programa se detiene.

#### Atrapar excepciones: `try` y `except`

Para _atrapar_ una excepción, usá un bloque `try-except`. Podés probar el siguiente fragmento de código pegándolo en un archivo:

```python
numero_valido = False
while not numero_valido:
    try:
        a = input('Ingresá un número entero: ')
        n = int(a)
        numero_valido = True
    except ValueError:
        print('No es válido. Intentá de nuevo.')
print(f'Ingresaste {n}.')
```

Python ejecuta las instrucciones del bloque `try`. Si alguna levanta una excepción de tipo `ValueError`, el resto del bloque no se ejecuta y se pasa directamente al bloque `except`. En este ejemplo, si se ingresa una letra, `int(a)` levanta un `ValueError`: la instrucción `numero_valido = True` no se ejecuta, se imprime el aviso y el ciclo se repite. Probalo ingresando letras, números con decimales y números enteros.

Probá también qué ocurre si querés salir presionando las teclas `Ctrl+C`: se genera una excepción de tipo `KeyboardInterrupt`, que no es atrapada porque el `except` solo atrapa `ValueError`, y el programa termina. Si escribís `except:` sin indicar ningún tipo, se atrapan *todas* las excepciones, incluso `KeyboardInterrupt`: el ciclo no termina hasta que ingreses un número válido. Por eso conviene indicar siempre qué tipo de excepción querés atrapar.

#### ¿Prevenir con `if` o atrapar con `try`?

Las dos estrategias son válidas. Verificar con un `if` es claro cuando es fácil decir de antemano qué es un dato válido, como "el campo no está vacío". Pero a veces es más difícil: ¿cómo verificás con un `if` que una cadena representa un número entero? Puede tener signo, espacios... En esos casos lo más simple es intentar la conversión y atrapar el error, porque `int()` es quien mejor sabe qué puede convertir.

#### Levantar excepciones: `raise`

Tu código también puede levantar excepciones, con la instrucción `raise`. Por ejemplo:

```python
def preguntar_edad(nombre):
    edad = int(input(f'Ingresá tu edad, {nombre}: '))
    if edad < 0:
        raise ValueError('La edad no puede ser negativa.')
    return edad
```

Probá correrla ingresando tu edad real, una edad escrita con letras (como "ocho") y una edad negativa (-3). En los dos últimos casos el programa se detiene con un `ValueError`: el primero lo levanta `int()` y el segundo, nuestro `raise`. Quien llama a la función puede atrapar ambos de la misma manera:

```python
for nombre in ['Pedro', 'Juan', 'Caballero']:
    try:
        edad = preguntar_edad(nombre)
        print(f'{nombre} tiene {edad} años.')
    except ValueError:
        print(f'{nombre} no ingresó una edad válida.')
```

Con `except ... as e` podés guardar la excepción en una variable para, por ejemplo, mostrar su mensaje. Si una función `autenticar(nombre)` levanta una excepción así:

```python
if nombre not in autorizados:
    raise RuntimeError(f'{nombre} no autorizado')
```

quien la llama puede atraparla y mostrar el mensaje que trae:

```python
try:
    autenticar(nombre)
except RuntimeError as e:
    print(e)        # imprime, por ejemplo: Juana no autorizado
```

### Administración de excepciones

Una excepción se propagará hasta el primer `except` que coincida con ella.

```python
def grok():
    ...
    raise RuntimeError('Epa!')   # Levanta una excepción acá

def spam():
    grok()                        # Esta llamada va a levantar una excepción

def bar():
    try:
        spam()
    except RuntimeError as e:     # Acá atrapamos la excepción
        ...

def foo():
    try:
        bar()
    except RuntimeError as e:     # Por lo tanto la excepción no llega acá
        ...

foo()
```

Para administrar la excepción, usá instrucciones en el bloque `except`. Cualquier instrucción hará que Python considere a la excepción como administrada, incluso un `pass` pero lo mejor es realizar acciones relacionadas con la excepción específica a administrar. 

```python
def grok():
    ...
    raise RuntimeError('Epa!')

def bar():
    try:
        grok()
    except RuntimeError as e:   # Excepción atrapada
        instrucciones           # Ejecuta estos comandos
        instrucciones
        ...

bar()
```

Una vez atrapada la excepción, la ejecución continúa en la primera instrucción a continuación del `try-except`.

```python
def grok():
    ...
    raise RuntimeError('Epa!')

def bar():
    try:
        grok()
    except RuntimeError as e:      # Excepción atrapada
        instrucciones
        instrucciones
        ...
    instrucciones                  # La ejecución del programa 
    instrucciones                  # continúa acá
    ...

bar()
```

### Excepciones integradas

Hay más de una veintena de tipos de excepciones ya integradas en Python. Normalmente, el nombre de la excepción indica qué anduvo mal (por ejemplo, se levanta un  `ValueError` si el valor suministrado no es adecuado). La siguiente no es una lista completa. Vas a encontrar más en la [documentación del lenguaje](https://docs.python.org/3/library/exceptions.html#bltin-exceptions).

```python
ArithmeticError
AssertionError
EOFError
FileNotFoundError
ImportError
IndexError
KeyboardInterrupt
KeyError
MemoryError
NameError
OSError
RuntimeError
SyntaxError
TypeError
ValueError
ZeroDivisionError
```

Algunas de ellas son casos particulares de otras. Por ejemplo, `FileNotFoundError` (se quiso abrir un archivo que no existe) es un caso particular de `OSError` (errores del sistema operativo, como los que ocurren al abrir, leer o escribir archivos), y `ZeroDivisionError` (división por cero) es un caso particular de `ArithmeticError`. Si atrapás `OSError`, también atrapás `FileNotFoundError`. En código viejo vas a encontrar `IOError` o `EnvironmentError`: hoy son otros nombres de `OSError`.

### Valores asociados a excepciones

Usualmente las excepciones llevan valores asociados, que te dan más información sobre la causa precisa del error. Este valor puede ser una cadena (*string*) o una tupla con valores diversos (por ejemplo un código de error y un texto explicando ese código). 

```python
raise RuntimeError('Nombre de usuario inválido')
```

La instancia de la variable suministrada a `except` (en nuestros ejemplos `e`) lleva asociado este valor. 

```python
try:
    ...
except RuntimeError as e:   
    # `e` contiene la excepción lanzada con su mensaje específico
    ...
```

`e` es una instancia del mismo tipo que la excepción, aunque si la imprimís suele tener aspecto de una cadena de caracteres.

```python
except RuntimeError as e:
    print('Fracasé. Motivo:', e)
```

### Podés atrapar múltiples excepciones

Es posible atrapar diferentes tipos de excepciones en la misma porción de código, si incluís varios `except` en tu `try:`.

```python
try:
    ...
except LookupError as e:
    ...
except RuntimeError as e:
    ...
except OSError as e:
    ...
except KeyboardInterrupt as e:
    ...
```

Como alternativa, si las vas a procesar a todas de la misma manera, las podés agrupar:

```python
try:
    ...
except (OSError, LookupError, RuntimeError) as e:
    ...
```

### Todas las excepciones

Para atrapar casi cualquier excepción, se usa `Exception` así (no incluye `KeyboardInterrupt` ni la salida con `sys.exit()`, que no se consideran errores del programa): 

```python
try:
    ...
except Exception:           # PELIGRO. (ver abajo)
    print('Hubo un error')
```

En general es mala idea "administrar" las excepciones de este modo, porque no te da ninguna pista de por qué falló el programa. Sólo sabés que "Hubo un error".

### Así NO se atrapan excepciones. 

Así es como NO debe hacerse la administración de excepciones.

```python
try:
    hacer_algo()
except Exception:
    print('Hubo un error.')
```

Esto atrapa casi todos los errores posibles, y puede complicar mucho el debugging cuando el código falla por algún motivo que no esperabas (por ejemplo, falta algún módulo de Python y lo único que obtenés es "Hubo un error").

### Así es un poco mejor.

Si vas a atrapar casi todas las excepciones con `Exception`, acá hay un modo algo más decente:

```python
try:
    hacer_algo()
except Exception as e:
    print('Hubo un error. Porque...', e)
```

`Exception` incluye casi todas las excepciones, de modo que no sabés cuál atrapaste.
Al menos esta versión te informa el motivo específico del error. Siempre es bueno tener alguna forma de ver o informar errores cuando atrapás excepciones de forma tan general. 

Sin embargo, por lo general es mejor atrapar errores específicos, y sólo aquellos que podés administrar. Errores que no sepas administrar, dejalos correr (tal vez alguna otra porción de código los atrape y administre correctamente o tal vez lo mejor sea detener la ejecución).

### Re-lanzar una excepción

Si necesitás hacer algo en respuesta a una excepción pero no querés administrarla, podés usar `raise` para volver a lanzar la misma excepción.

```python
try:
    hacer_algo()
except Exception as e:
    print('Hubo un error. Porque...', e)
    raise
```

Esto te permite, por ejemplo, llevar un registro de las excepciones (*log*) sin administrarla, y re-lanzarla para administrarla adecuadamente más tarde.

### Buenas prácticas al administrar excepciones

No atrapes excepciones que no vayas a manejar adecuadamente. Dejalas caer ruidosamente. Si es importante, alguien se va a encargar del problema. Sólo atrapá excepciones si *sos ese "alguien"*. Es decir: sólo atrapá aquellos errores que podés administrar elegantemente de forma que permita que el programa se siga ejecutando.

### La instrucción `finally`.

`finally` especifica que esa porción de código debe ejecutarse sin importar si una excepción fue atrapada o no.

```python
f = open('resultados.txt', 'w')
try:
    f.write('Resultados del experimento\n')
    ...
finally:
    f.close()  # esto SIEMPRE se ejecuta. Haya o no haya excepciones.
```

Una estructura como ésa resulta en un manejo seguro de los recursos disponibles (archivos, conexiones, hardware, etc.): el archivo se cierra aunque algo falle mientras escribimos. De hecho, esto es lo que hace por vos la instrucción `with open(...) as f:` que venimos usando: al terminar el bloque `with` el archivo se cierra, haya habido o no una excepción.

## Ejercicios

Trabajá siempre con las últimas versiones de tus archivos. Por favor, copiá los archivos `fileparse.py` e `informe_funciones.py` a la carpeta de ejercicios de la clase actual, y cambiá el nombre de `informe_funciones.py` para llamarlo `informe_final.py` (¿no te da esperanzas que se llame así?). Vamos a trabajar con estos dos archivos.

### Ejercicio 8.1: Lancemos excepciones
Copiá el archivo `fileparse.py` al directorio de ejercicios de la clase actual. La última versión que deberías tener, es la correspondiente al [Ejercicio 7.6](../07_Organizacion/02_Funciones.md#ejercicio-76-trabajando-sin-encabezados).
La función `parse_csv()` permite seleccionar algunas columnas, pero eso sólo funciona si el archivo de entrada tiene encabezados.

Modificá tu código para que lance una excepción en caso que ambos parámetros `select` y `has_headers=False` sean pasados juntos. Y que resulte: 

```python
>>> parse_csv('../Data/precios.csv', select=['nombre', 'precio'], has_headers=False)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "fileparse.py", line 9, in parse_csv
    raise RuntimeError("Para seleccionar, necesito encabezados.")
RuntimeError: Para seleccionar, necesito encabezados.
>>>
```

Ahora que agregaste este control, te estarás preguntando si no deberías comprobar otras cosas también en tu función. Por ejemplo, ¿deberías comprobar que `nombre_archivo` sea una cadena, que `types` sea una lista y otras cosas de ese estilo? 

Como regla general, es mejor no controlar esas cosas, y dejar que el programa dé un error ante entradas inválidas. El mensaje de error va a darte una idea del origen del problema y te va ayudar a solucionarlo.

El motivo principal para agregar controles de calidad sobre los parámetros de entrada es evitar que tu programa sea ejecutado en condiciones que no tienen sentido. Si le pedís que haga algo que requiere encabezados y simultáneamente le decís que no existen encabezados, implica que estás usando la función incorrectamente. La idea general es estar protegido contra situaciones que "no deberían suceder" pero podrían. 


### Ejercicio 8.2: Atrapemos excepciones
La función `parse_csv()` que escribiste está destinada a procesar un archivo completo. Pero en una situación real, es posible que los archivos CSV de entrada estén "rotos", ausentes, o que su contenido no se adecúe al formato esperado. Probá esto:  

```python
>>> camion = parse_csv('../Data/missing.csv', types=[str, int, float])
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "fileparse.py", line 36, in parse_csv
    fila = [func(val) for func, val in zip(types, fila)]
ValueError: invalid literal for int() with base 10: ''
>>>
```
El error es: el texto `''` es inválido para la función `int()`.

Modificá la función `parse_csv()` de modo que atrape todas las excepciones de tipo `ValueError` generadas durante el armado de los registros a devolver e imprima un mensaje de advertencia para las filas que no pudieron ser convertidas. Estas filas no deben ser procesadas (ya que no se puede hacer adecuadamente), y deben ser omitidas en el resultado de la función.

Este mensaje deberá incluir el número de fila que causó el problema y el motivo por el cual falló la conversión. Para probar tu nueva función, intentá procesar `Data/missing.csv`. Debería darte algo así:  

```python
>>> camion = parse_csv('../Data/missing.csv', types=[str, int, float])
Fila 4: No pude convertir ['Mandarina', '', '51.23']
Fila 4: Motivo: invalid literal for int() with base 10: ''
Fila 7: No pude convertir ['Naranja', '', '70.44']
Fila 7: Motivo: invalid literal for int() with base 10: ''
>>>
>>> camion
[{'nombre': 'Lima', 'cajones': 100, 'precio': 32.2}, {'nombre': 'Naranja', 'cajones': 50, 'precio': 91.1}, {'nombre': 'Caqui', 'cajones': 150, 'precio': 103.44}, {'nombre': 'Durazno', 'cajones': 95, 'precio': 40.37}, {'nombre': 'Mandarina', 'cajones': 50, 'precio': 65.1}]
>>>
```


### Ejercicio 8.3: Errores silenciados
Modificá `parse_csv()` de modo que quien lo use pueda silenciar los informes de errores en el parseo de los datos que agregaste antes, con un parámetro `silence_errors`. Por ejemplo:

```python
>>> camion = parse_csv('../Data/missing.csv', types=[str, int, float], silence_errors=True)
>>> camion
[{'nombre': 'Lima', 'cajones': 100, 'precio': 32.2}, {'nombre': 'Naranja', 'cajones': 50, 'precio': 91.1}, {'nombre': 'Caqui', 'cajones': 150, 'precio': 103.44}, {'nombre': 'Durazno', 'cajones': 95, 'precio': 40.37}, {'nombre': 'Mandarina', 'cajones': 50, 'precio': 65.1}]
>>>
```

Este nuevo parámetro debe ser opcional, y su valor por omisión debe ser `False`.
Guardá estos cambios que los vamos a usar más adelante.

### Comentarios

Lograr un buen manejo o administración de errores es una de las partes más difíciles en la mayoría de los programas. Estás intentando prever imprevistos. Como regla general, no silencies los errores. Es mejor informar los problemas y darle a quien usa el programa la opción de silenciarlos explícitamente. Un buen diálogo entre el código y quien lo usa facilita el debugging y el buen uso del programa. 


[Contenidos](../Contenidos.md) \| [Anterior (1 Repaso de temas pasados)](01_Repaso.md) \| [Próximo (3 El módulo principal)](03_Modulo_principal.md)


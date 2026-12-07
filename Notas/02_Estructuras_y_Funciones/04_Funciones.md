[Contenidos](../Contenidos.md) \| [Anterior (3 Manejo de archivos)](03_Archivos.md) \| [Próximo (5 Tipos y estructuras de datos)](05_TiposDatos.md)

# 2.4 Funciones

A medida que tus programas se vuelven más largos y complejos, vas a necesitar organizarte. En esta sección vamos a introducir brevemente funciones y módulos de la biblioteca, y vamos a ver qué pasa cuando algo sale mal durante la ejecución.
Acá hay un [video introductorio](https://youtu.be/5OOqvYhf65A) al tema de funciones.

### Funciones a medida

Usá funciones para encapsular código que quieras reutilizar. El siguiente ejemplo muestra una definición de una función:

```python
def sumcount(n):
    '''
    Devuelve la suma de los primeros n enteros
    '''
    total = 0
    while n > 0:
        total += n
        n -= 1
    return total
```

Para llamar a una función:

```python
a = sumcount(100)
```

En el ejemplo aparecen dos abreviaturas muy usadas: `total += n` es una forma corta de escribir `total = total + n`, y `n -= 1` equivale a `n = n - 1`.

Una función es una serie de instrucciones que realiza una tarea y devuelve un resultado. La palabra  `return` es necesaria para explicitar el valor de retorno de la función.

### Funciones de la biblioteca

Python trae una gran biblioteca estándar.
Los módulos de esta biblioteca se cargan usando `import`.
Por ejemplo:

```python
import math
x = math.sqrt(10)

import urllib.request
u = urllib.request.urlopen('http://www.python.org/')
data = u.read()
```

Vamos a estudiar bibliotecas y módulos en detalle más adelante.

### Errores y excepciones

Las funciones informan los errores como excepciones. Dado que una excepción interrumpe la ejecución de una función, la misma puede generar que todo el programa se detenga si no es administrada adecuadamente.

Probá por ejemplo lo siguiente en tu intérprete:

```python
>>> int('N/A')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    int('N/A')
    ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: 'N/A'
>>>
```

Para poder entender qué pasó (debuguear), el mensaje describe cuál fue el problema, dónde ocurrió y un poco de la historia (traceback) de los llamados que terminaron en este error.

### Prevenir errores

Cuando un programa se detiene con una excepción, el traceback es la primera pista para encontrar el problema. Muchas veces el problema está en los datos: un archivo con un valor faltante, un texto donde esperábamos un número. Por ahora, la forma de evitar que el programa se detenga es *prevenir* el error: verificar los datos antes de usarlos, por ejemplo con un `if`.

```python
valor = 'N/A'
if valor != 'N/A':
    n = int(valor)
else:
    print('No hay dato.')
```

En la [Sección 8.2](../08_Diseño_y_Especificacion/02_Excepciones.md#82-control-de-errores) vamos a ver otra estrategia: dejar que la excepción ocurra, *atraparla* y decidir qué hacer.

## Ejercicios

### Ejercicio 2.5: Definir una función
Probá primero definir una función simple:

```python
>>> def saludar(nombre):
        'Saluda a alguien'
        print('Hola', nombre)

>>> saludar('Guido')
Hola Guido
>>> saludar('Paula')
Hola Paula
>>>
```

Si la primera instrucción de una función es una cadena, sirve como documentación de la función. Probalo escribiendo `help(saludar)` para ver cómo la muestra.

### Ejercicio 2.6: Transformar un script en una función
Transformá el programa `costo_camion.py`  (que escribiste en el [Ejercicio 2.2](../02_Estructuras_y_Funciones/03_Archivos.md#ejercicio-22-lectura-de-un-archivo-de-datos) de la sección anterior) en una función `costo_camion(nombre_archivo)`.  Esta función recibe un nombre de archivo como entrada, lee la información sobre los cajones que cargó el camión y devuelve el costo de la carga de frutas como una variable de punto flotante.

Para usar tu función, cambiá el programa de forma que se parezca a esto:

```python
def costo_camion(nombre_archivo):
    ...
    # Tu código
    ...

costo = costo_camion('../Data/camion.csv')
print('Costo total:', costo)
```

Cuando ejecutás tu programa, deberías ver la misma salida impresa que antes. Una vez que lo hayas corrido, podés llamar interactivamente a la función escribiendo esto:

```bash
bash $ python3 -i costo_camion.py
```

Esto va a ejecutar el código en el programa y dejar abierto el intérprete interactivo.

```python
>>> costo_camion('../Data/camion.csv')
47671.15
>>>
```

Es útil para testear y debuguear poder interactuar interactivamente con tu código.


### Ejercicio 2.7: Buscar precios
A partir de lo que hiciste en el [Ejercicio 2.3](../02_Estructuras_y_Funciones/03_Archivos.md#ejercicio-23-precio-de-la-naranja), escribí una función `buscar_precio(fruta)` que busque en archivo `../Data/precios.csv` el precio de determinada fruta (o verdura) y lo imprima en pantalla. Si la fruta no figura en el listado de precios, debe imprimir un mensaje que lo indique.


```python
>>> buscar_precio('Frambuesa')
El precio de un cajón de Frambuesa es: 34.35
>>> buscar_precio('Kale')
Kale no figura en el listado de precios.
```

Guardá este código en un archivo `buscar_precios.py` para entregar al final de la clase.

Acá te dejamos un [video](https://youtu.be/urLFDsfXsug) en el que resolvemos un ejercicio similar al [Ejercicio 2.7](../02_Estructuras_y_Funciones/04_Funciones.md#ejercicio-27-buscar-precios) de diferentes formas, usando for y usando while.

### Ejercicio 2.8: Datos faltantes
¿Qué pasa si intentás usar la función `costo_camion()` con un archivo que tiene datos faltantes?

```python
>>> costo_camion('../Data/missing.csv')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "costo_camion.py", line 11, in costo_camion
    ncajones = int(fields[1])
ValueError: invalid literal for int() with base 10: ''
>>>
```

El programa termina con un error. Leé el traceback: ¿en qué línea falló?, ¿qué valor no pudo convertir? Abrí `missing.csv` con un editor y fijate qué tienen de particular las filas problemáticas.

A esta altura tenés que tomar una decisión. Para que el programa funcione podés editar el archivo CSV de entrada para corregirlo (borrando líneas o completando la información) o podés modificar el código para que maneje las líneas *incorrectas* de alguna manera.

Modificá el programa `costo_camion.py` para que, antes de convertir los valores de una fila, verifique con un `if` que no estén vacíos. Si falta algún dato, tiene que imprimir un aviso (warning) y seguir procesando el resto del archivo:

```python
>>> costo_camion('../Data/missing.csv')
Faltan datos de Mandarina
Faltan datos de Naranja
30381.15
>>>
```

Vamos a retomar el tema de administración de errores en la Unidad 8.

### Ejercicio 2.9: Funciones de la biblioteca
Python viene con una gran biblioteca estándar de funciones útiles. En este caso el módulo `csv` podría venirnos muy bien. Podés usarlo cada vez que tengas que leer archivos CSV. Acá va un ejemplo de cómo funciona.

```python
>>> import csv
>>> f = open('../Data/camion.csv')
>>> rows = csv.reader(f)
>>> headers = next(rows)
>>> headers
['nombre', 'cajones', 'precio']
>>> for row in rows:
        print(row)

['Lima', '100', '32.2']
['Naranja', '50', '91.1']
['Caqui', '150', '103.44']
['Mandarina', '200', '51.23']
['Durazno', '95', '40.37']
['Mandarina', '50', '65.1']
['Naranja', '100', '70.44']
>>> f.close()
>>>
```

Una cosa buena que tiene el módulo `csv` es que maneja solo una gran variedad de detalles de bajo nivel, como el problema de las comillas o la separación con comas de los datos. Por ejemplo, si un dato contiene una coma (como el nombre `Naranja, de ombligo`), en el archivo CSV ese dato va entre comillas, para que esa coma no se confunda con un separador:

```csv
"Naranja, de ombligo",50,91.1
```

Si cortás esa línea con `split(',')`, queda mal partida:

```python
>>> linea = '"Naranja, de ombligo",50,91.1'
>>> linea.split(',')
['"Naranja', ' de ombligo"', '50', '91.1']
```

En cambio, el lector del módulo `csv` la interpreta bien y además saca las comillas: devuelve `['Naranja, de ombligo', '50', '91.1']`.


Modificá tu programa `costo_camion.py` para que use el módulo `csv` para leer los archivos CSV y probalo en un par de los ejemplos anteriores.


[Contenidos](../Contenidos.md) \| [Anterior (3 Manejo de archivos)](03_Archivos.md) \| [Próximo (5 Tipos y estructuras de datos)](05_TiposDatos.md)


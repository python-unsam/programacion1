[Contenidos](../Contenidos.md) \| [Anterior (2 Control de errores)](02_Excepciones.md) \| [Próximo (4 Cuestiones de diseño)](04_Flexibilidad.md)

# 8.3 El módulo principal
 
En esta sección introducimos el concepto de **módulo principal**. Dejamos [este video](https://youtu.be/TsWym9qYs4M) con una introducción breve a esta sección y la siguiente.

### Función principal

En muchos lenguajes de programación existe el concepto de método o función *principal*. 

```c
// c / c++
int main(int argc, char *argv[]) {
    ...
}
```

```java
// java
class myprog {
    public static void main(String args[]) {
        ...
    }
}
```
Se refiere a la primera función que es ejecutada cuando corremos un programa.

### Módulo principal en Python

Python no tiene una función o método principal. En su lugar existe un *módulo principal* y éste será el archivo con código fuente que se ejecuta primero.

```bash
bash % python3 prog.py
...
```

El archivo que le pases al intérprete al invocarlo será el módulo principal. No importa cómo lo llames.

### Chequear `__main__` 

Es una práctica estándar usar la siguiente construcción en módulos que son ejecutados como scripts principales: 

```python
# prog.py
...
if __name__ == '__main__':
    # Soy el programa principal ...
    comandos
    ...
```

Los comandos dentro del `if` constituyen el *programa principal*. Si el `if` no se cumple, el módulo es leído y las funciones se definen y las podés invocar desde otro módulo, pero no se ejecutan los comandos bajo ese `if`. 



### Módulo principal vs. módulo importado

Cualquier archivo .py puede ejecutarse ya sea como el programa principal o como un módulo importado:  

```bash
bash % python3 prog.py # Corriendo como principal
```

```python
import prog   # Corriendo como módulo importado
```

La variable `__name__` es el nombre del módulo. Sin embargo, esta variable  `__name__` valdrá `__main__` si ese módulo está siendo ejecutado como el script principal. 

Normalmente deseamos que los comandos que son parte del comportamiento del script en modo *principal* sólo se ejecuten si efectivamente el script es el módulo principal. No queremos que esos comandos se ejecuten si el módulo fue importado. Por ejemplo, cuando en la materia queremos aplicar una corrección automática, y para eso queremos importar tu código para testear funciones, pero no queremos que se ejecuten los llamados a esas funciones que hiciste vos para testearlas.

Por lo tanto es común escribir una condición `if` que decida cómo se va a portar el código cuando éste puede ser usado de ambas maneras.  

```python
if __name__ == '__main__':
    # Esto no se ejecuta en un módulo importado ...
```

### Modelo de programa

Éste es un modelo usual para escribir un programa en Python. Esta configuración permite importar el módulo y acceder a sus funciones, o ejecutarlo como un programa:

```python
# prog.py
# Comandos import (bibliotecas o módulos)
import modules

# Funciones
def spam():
    ...

def blah():
    ...

# Función principal
def f_principal():
    ...

if __name__ == '__main__':
    f_principal()
```

### Herramientas para la consola 

Python se usa muy frecuentemente para correr herramientas desde la línea de comandos. En clase vimos algún ejemplo:

```bash
bash % python3 informe_final.py ../Data/camion.csv ../Data/precios.csv
```

Esto permite que los scripts sean ejecutados desde la terminal para correr ciertos procesos automáticos, ejecutar tareas en segundo plano, etc.

### Argumentos en la línea de comandos

Python interpreta una línea de comandos como una lista de cadenas de texto.

```bash
bash % python3 informe_final.py ../Data/camion.csv ../Data/precios.csv
```

Como el script `informe_final.py` no está preparado para leer parámetros, no los va a usar. Igual, podés acceder a esta lista de cadenas usando `sys.argv`. Por ejemplo, si usás el parámetro `-i` para invocar a Python de modo que el intérprete interactivo no termine luego de llamar a `informe_final.py` con los parámetros anteriores

```bash
bash % python3 -i informe_final.py ../Data/camion.csv ../Data/precios.csv
```
luego podrás ver el contenido de esta lista:

```python
# Llamado como recién, sys.argv contiene
import sys
sys.argv  # ['informe_final.py', '../Data/camion.csv', '../Data/precios.csv']
```

Ahora vamos a hacer que los tenga en cuenta. El siguiente es un ejemplo de script simple para procesar los argumentos recibidos al invocarlo desde la terminal. Te permite usar tu script para generar el informe con archivos de diferentes camiones o precios, pasados como parámetros por la línea de comandos:

```python
import sys

if len(sys.argv) != 3:
    raise SystemExit(f'Uso adecuado: {sys.argv[0]} archivo_camion archivo_precios')
camion = sys.argv[1]
precios = sys.argv[2]
...
```

Para ir un poco más allá, podés mirar el módulo [argparse](https://docs.python.org/3/library/argparse.html#module-argparse) de Python, que permite escribir interfaces para programas que corren por línea de comandos de una manera amigable y profesional.


### Standard I/O

Los archivos de entrada y salida estándar (Standard Input / Output (stdio)) son archivos que se portan como archivos normales, pero están definidos por el sistema operativo.

```python
sys.stdout
sys.stderr
sys.stdin
```

Por omisión, la salida impresa es dirigida a `sys.stdout` (usualmente la pantalla), la entrada se lee de `sys.stdin` (usualmente el teclado), y la recapitulación de errores es dirigida a `sys.stderr` (usualmente, la pantalla otra vez).

Las entradas y salidas de *stdio* pueden estar ligadas al teclado, a la pantalla, a una impresora, a diferentes archivos o incluir cosas más extrañas como pipes, etc.

```bash
bash % python3 prog.py > resultados.txt
# o si no
bash % cmd1 | python3 prog.py | cmd2
```

Esta sintaxis se llama "piping" o redireccionamiento y significa: ejecutar cmd1, enviar su salida como entrada a prog.py invocado desde la terminal, y la salida de éste será la entrada para cmd2.

### Terminación del programa

La terminación y salida del programa se administran a través de excepciones.

```python
raise SystemExit
raise SystemExit(codigo_salida)
raise SystemExit('Mensaje informativo')
```

O, alternativamente:

```python
import sys
sys.exit(codigo_salida)
```

Es estándar que un código de salida de `0` indique que no hubo problemas y otro valor, que los hubo, donde el valor indica qué tipo de problema hubo. 

### El comando `#!` 

Bajo Unix (Linux es un Unix) una línea que comienza con `#!` ejecutará un script en el intérprete Python. Por ejemplo, si agregás la siguiente línea al comienzo de tu script podés ejecutar directamente el script (sin invocar manualmente a Python en la misma línea).


```python
#!/usr/bin/env python3
# prog.py
...
```

Bajo Linux, para ejecutar el archivo `prog.py` vas a necesitar habilitar su permiso de ejecución. Podés habilitar este permiso de ejecución así ... (bajo windows esto no es necesario, ya que el programa que estás ejecutando es formalmente el intérprete de Python): 

```bash
bash % chmod +x prog.py
# Ahora lo podés ejecutar
bash % ./prog.py
... salida ...
```

*Observación: Al iniciar un script Python en Windows, se lee la línea que comienza con `#!` dentro del script para saber qué versión del intérprete invocar.*

### Modelo de script con parámetros

Para terminar, éste es un modelo usual de programa en Python que se ejecuta invocado desde la terminal.

```python
#!/usr/bin/env python3
# prog.py

# Import (bibliotecas)
import sys
import modules

# Funciones
def spam():
    ...

def blah():
    ...

# Función principal
def f_principal(parametros):
    # Analizar la línea de comandos,
    # usando la variable parametros en lugar
    # de sys.argv, donde corresponda
    ...

if __name__ == '__main__':
    f_principal(sys.argv)
```

_Observación: Este modelo es flexible porque te permite escribir programas que podés llamar desde la terminal pasándole parámetros o ejecutar directamente dentro de un intérprete usando `import` y llamando a su función `f_principal` como veremos en los siguientes ejercicios._



## Ejercicios

Recordá trabajar siempre con las últimas versiones de tus archivos.

Te proponemos, con lo que ahora sabés sobre funciones, módulos y llamados desde el sistema operativo, que conviertas un programa ya existente en un módulo importable, que sólo ejecute código si lo llamamos desde el sistema operativo con parámetros.


### Ejercicio 8.4: Función principal
En la Sección 3.3 modificaste el programa `rebotes.py` del [Ejercicio 1.5](../01_Intro_a_Python/03_Hello_world.md#ejercicio-15-la-pelota-que-rebota) para poder pasarle la altura inicial desde la línea de comandos: es el ejercicio sin número que está al comienzo de los [ejercicios de esa sección](../03_Contenedores_y_Errores/03_Llamados_desde_cmd.md#ejercicios), que después completaste en el [Ejercicio 3.10](../03_Contenedores_y_Errores/03_Llamados_desde_cmd.md#ejercicio-310-parámetros-por-omisión). Queremos, además, poder usar el poder de cálculo incluido en ese script desde otro programa escrito en Python, sin perder la capacidad de ejecución desde el sistema operativo.

Copiá tu archivo `rebotes.py` a la carpeta de esta clase y reorganizalo así:

* Una función `rebotar(altura, n_rebotes)` que imprima las alturas que alcanza la pelota en sus primeros `n_rebotes` rebotes, si se la arroja desde `altura` metros. Como en el Ejercicio 1.5, en cada rebote la pelota sube 3/5 de la altura desde la que cayó. Cada línea debe tener el número de rebote y la altura alcanzada con dos decimales, separados por un espacio.
* Una función `f_principal(parametros)` que reciba una lista de parámetros como `sys.argv`, tome de ahí la altura inicial (`parametros[1]`, que puede tener decimales) y la cantidad de rebotes (`parametros[2]`, un entero) y llame a `rebotar`.
* Al final, el bloque `if __name__ == '__main__':` que llame a `f_principal(sys.argv)`.

La idea es lograr el siguiente comportamiento dual. Desde la terminal:

```bash
bash % python3 rebotes.py 50 5
1 30.00
2 18.00
3 10.80
4 6.48
5 3.89
```

Y desde el intérprete de Python, donde importar el módulo no imprime nada:

```python
>>> import rebotes as rb
>>> rb.rebotar(50, 5)
1 30.00
2 18.00
3 10.80
4 6.48
5 3.89
>>>
```

_Observación:_ En Windows, en lugar de `python3` puede que tengas que escribir `py` o `python`.

### Ejercicio 8.5: Función principal del informe y del costo
Usando estas ideas, agregá a tu programa `informe_final.py` una función `f_principal()` que tome una lista de parámetros en la línea de comandos y produzca la misma salida que antes.

```bash
bash % python3 informe_final.py ../Data/camion.csv ../Data/precios.csv
```

También deberías poder ejecutarlo del siguiente modo dentro del intérprete interactivo de Python:

```python
>>> import informe_final
>>> informe_final.f_principal(['informe_final.py', '../Data/camion.csv', '../Data/precios.csv'])
    Nombre    Cajones     Precio     Cambio
---------- ---------- ---------- ----------
      Lima        100      $32.2       8.02
   Naranja         50      $91.1      15.18
     Caqui        150    $103.44       2.02
 Mandarina        200     $51.23      29.66
   Durazno         95     $40.37      33.11
 Mandarina         50      $65.1      15.79
   Naranja        100     $70.44      35.84
>>>
```

Copiá el archivo `costo_camion.py` al directorio de la clase actual y actualizalo para que ahora importe `informe_final` en vez de `informe_funciones`. Luego, modificalo para que incluya una función similar `f_principal()` que te permita hacer esto:

```python
>>> import costo_camion
>>> costo_camion.f_principal(['costo_camion.py', '../Data/camion.csv'])
Costo total: 47671.15
>>>
```

### Ejercicio 8.6: Hacer un script
Finalmente, modificá tus programas `informe_final.py` y `costo_camion.py` para que puedan ser ejecutados como scripts desde la línea de comandos:

```bash
bash % python3 informe_final.py ../Data/camion.csv ../Data/precios.csv
    Nombre    Cajones     Precio     Cambio
---------- ---------- ---------- ----------
      Lima        100      $32.2       8.02
   Naranja         50      $91.1      15.18
     Caqui        150    $103.44       2.02
 Mandarina        200     $51.23      29.66
   Durazno         95     $40.37      33.11
 Mandarina         50      $65.1      15.79
   Naranja        100     $70.44      35.84

bash % python3 costo_camion.py ../Data/camion.csv
Costo total: 47671.15
```

_Aclaración:_  En el ejercicio anterior ya agregaste una función `f_principal()` a tu código. En este simplemente deberías verificar si `__name__ == '__main__'` y llamar a esa función para que se ejecute automáticamente cuando llames a tu programa desde la línea de comandos. 


[Contenidos](../Contenidos.md) \| [Anterior (2 Control de errores)](02_Excepciones.md) \| [Próximo (4 Cuestiones de diseño)](04_Flexibilidad.md)


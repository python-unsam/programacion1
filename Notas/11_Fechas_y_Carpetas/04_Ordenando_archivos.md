[Contenidos](../Contenidos.md) \| [Anterior (3 Manejo de archivos y carpetas)](03_Archivos_y_Directorios.md) \| [Próximo (5 Cierre de la clase)](05_Cierre.md)

# 11.4 Ordenar archivos en Python

En esta sección vamos a integrar las últimas dos secciones con lo que vimos en unidades anteriores. La idea es que descomprimas [este archivo](./ordenar.zip) en tu carpeta `../Data` y escribas un script que trabaje con los archivos que contiene.

Esta sección tiene dos ejercicios.

### Ejercicio 11.5: Recorrer el árbol de archivos
Definí una función llamada `archivos_png(directorio)` que arme una lista de todos los archivos .png que se encuentren en un directorio dado o en alguno de sus subdirectorios.

Probá tu función con distintos directorios. Por ejemplo

```python
>>> archivos_png('../Data/ordenar')
['good_code_20190621.png',
 'git_20190503.png',
 'correlation_20200924.png',
 'duty_calls_20180321.png',
 'pregnant_20200102.png',
 'ppx_20180917.png',
 'twitter_bot_20181225.png',
 'standards_20190421.png',
 'unicode_20200718.png',
 'sandwich_20201002.png',
 'python_20190812.png']
```

Escribí un programa que dado un directorio, imprima en pantalla los nombres de todos los archivos `.png` que se encuentren en él o en *alguno* de sus subdirectorios. Tu programa debe poder ejecutarse desde la línea de comandos recibiendo como parámetro el directorio original a leer. Para esto, organizá tu código como lo indicamos en el [Ejercicio 8.4](../08_Diseño_y_Especificacion/03_Modulo_principal.md#ejercicio-84-función-principal). Primero los imports, luego las funciones (en este caso solamente la función `archivos_png()`), y luego el bloque con las instrucciones para el caso `__name__ == '__main__'`.

Guardá el script resultante en un archivo `listar_imgs.py`. 

Probá el programa desde la terminal, pasándole distintos directorios como parámetro.


### Ejercicio 11.6: Ordenar el árbol de archivos
Escribí un programa que te permita ordenar las imágenes PNG de esta carpeta. Guardalo en un archivo `ordenar_imgs.py`.

Tu script tiene que poder ejecutarse desde la línea de comandos recibiendo como parámetros el directorio a leer y el directorio destino. Por ejemplo:

```bash
python3 ordenar_imgs.py ../Data/ordenar ../Data/imgs_procesadas
```

Organizalo como en el ejercicio anterior: primero los imports, luego las funciones y al final el bloque `if __name__ == '__main__':` (que viste en la [Sección 8.3](../08_Diseño_y_Especificacion/03_Modulo_principal.md)), que lee los parámetros con `sys.argv` y hace el trabajo. El programa tiene que hacer lo siguiente:

1. Crear el directorio destino (en el ejemplo, `../Data/imgs_procesadas/`) si no existe.
2. Usar `os.walk()` para recorrer los archivos del directorio a leer (en el ejemplo, `../Data/ordenar/`) y de sus subcarpetas.
3. Cuando encuentre archivos con extensión `png`, los tiene que *procesar*. En este caso *procesar* significa:
    * Leer la fecha que se encuentra codificada en los últimos 8 caracteres de su nombre en el formato AAAAMMDD (año en 4 dígitos, mes en 2 y día en 2).
    * Usar la fecha obtenida para setear la fecha de última modificación (y de último acceso si no usás Windows).
    * Cambiarle el nombre al archivo para que no tenga más esos dígitos (ni el guión bajo).
    * Mover el archivo al directorio destino.
4. Los archivos que no son `png` no se modifican.
5. Al final, borrar todas las subcarpetas del directorio a leer que hayan quedado vacías.

_Observación:_ Este tipo de tareas se repite con mucha frecuencia. Tener la capacidad de automatizarlas mediante un script de Python te puede ahorrar muchísimo tiempo.


**Algunos puntos importantes:**

  * Te pedimos que modularices el procesamiento de los archivos `png`. Para eso, definí por un lado una función `procesar_nombre(fname)` que tome el nombre de un archivo y devuelva el nombre corregido y la fecha, y por el otro una función `procesar(fname, destino)` que reciba el camino a un archivo y el directorio destino, y procese ese archivo (que use la función anterior para renombrar, mover y modificar la fecha de cada archivo). La modularización del código es clave para que otras personas lo puedan entender y que sea sencillo de mantener.

```python
>>> procesar_nombre('correlation_20200924.png')
('correlation.png', datetime.datetime(2020, 9, 24, 0, 0))
```

  * Usá docstrings y comentarios en tu código de manera que sea legible.

  * Como las instrucciones que leen los parámetros y procesan los archivos quedan dentro del bloque `if __name__ == '__main__':`, al importar tu archivo no se ejecuta nada (y no se mueve ningún archivo). Así lo podés entregar tal como está, sin comentar nada.


[Contenidos](../Contenidos.md) \| [Anterior (3 Manejo de archivos y carpetas)](03_Archivos_y_Directorios.md) \| [Próximo (5 Cierre de la clase)](05_Cierre.md)


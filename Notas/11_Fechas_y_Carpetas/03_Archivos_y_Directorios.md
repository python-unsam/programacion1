[Contenidos](../Contenidos.md) \| [Anterior (2 Manejo de fechas y horas)](02_Fechas.md) \| [Próximo (4 Ordenar archivos en Python)](04_Ordenando_archivos.md)

# 11.3 Manejo de archivos y carpetas

Esta sección tiene un breve [video introductorio](https://youtu.be/SeaML1O8PaI) sobre el manejo de archivos y directorios desde Python.

## Manejo de archivos y directorios

Una carpeta o directorio es una colección de archivos y directorios. Python tiene el módulo `os` que ofrece muchas herramientas útiles para trabajar con directorios y archivos.

En esta sección vas a aprender cómo crear un directorio, renombrarlo, listar todos sus archivos y subdirectorios, etc.


### Obtener el directorio actual

Para obtener el directorio de trabajo actual, usamos el función `getcwd()` (_get current working directory_) del módulo `os`.

Esta función te devuelve el directorio actual en forma de cadena. En los ejemplos de esta sección suponemos que estás trabajando en la carpeta de esta unidad, `ejercicios_python/Clase11`:

```python
>>> import os
>>> os.getcwd()
'/home/usuario/ejercicios_python/Clase11'

```

Es importante ver que la salida dependerá del sistema operativo que estés usando. Por ejemplo, en Windows podrías obtener algo así: `'C:\\Users\\usuario\\ejercicios_python\\Clase11'`.



### Cambiar el directorio de trabajo

Podés cambiar de directorio usando la función `chdir()` (_change directory_). Los directorios pueden ser relativos o absolutos (en sistemas operativos basados en Unix '.' es el directorio actual, '..' es el directorio que contiene al actual, '/' es el directorio raíz).

```python
>>> os.chdir('../Data')              # entro en ../Data
>>> print(os.getcwd())
/home/usuario/ejercicios_python/Data
>>> os.chdir('..')                  # subo un nivel
>>> os.chdir('..')                  # subo otro nivel
>>> print(os.getcwd())
/home/usuario
>>> os.chdir('/home')
>>> print(os.getcwd())
/home
```

Para cambiar de directorio, le pasás el nuevo directorio como cadena a esta función.

En diferentes sistemas operativos las barras de directorio se escriben de diferentes maneras. Es recomendable usar el comando `os.path.join` como en el siguiente ejemplo de manera que tu código funcione independientemente del sistema operativo en el que se lo corra.

```python
>>> directorio = os.path.join('/home', 'usuario', 'ejercicios_python', 'Clase11')
>>> os.chdir(directorio)
```
En caso de usarlo en Windows, será similar a:
```python
>>> directorio = os.path.join('C:\\', 'Users', 'usuario', 'ejercicios_python', 'Clase11')
>>> os.chdir(directorio)
```

Usar directorios relativos al actual (que comienzan con './') y no absolutos (que comienzan con '/') facilita la portabilidad del código de una compu a otra.

## Listar directorios y archivos

La función `listdir()` toma un directorio (_path_ o camino) y devuelve una lista con todos los archivos y subdirectorios de un directorio. Si no se le pasa ningún parámetro, devuelve los del directorio de trabajo actual.

```python
>>> os.getcwd()
'/home/usuario/ejercicios_python/Clase11'
>>> os.listdir('../Data')

['camion2.csv',
 'missing.csv',
 'precios.csv',
 'camion.csv',
 'camion.dat',
 'temperaturas.npy',
 'camion_blancos.csv',
 'camion.csv.gz',
 'dowstocks.csv',
 'fecha_camion.csv',
 'arbolado-en-espacios-verdes.csv']
```

## Crear un nuevo directorio

Podés crear un directorio con la función `mkdir()`.

Esta función toma como argumento el path del nuevo directorio. Si no se especifica el path absoluto, el directorio nuevo se crea en el directorio de trabajo actual.

```python

>>> os.mkdir('test')          # creo el directorio test
>>> os.mkdir(os.path.join('test', 'carpeta'))  # creo el subdirectorio carpeta dentro de test
>>> os.listdir('test')
['carpeta']
```

## Renombrar un directorio o un archivo

Para renombrar un directorio o archivo, la función `rename()` toma dos argumentos, el viejo nombre y el nuevo nombre.

```python
>>> os.chdir('test')                     # entro en el directorio test
>>> os.listdir()
['carpeta']
>>> os.rename('carpeta','carpeta_nueva') # cambio el nombre de carpeta
>>> os.listdir()
['carpeta_nueva']
```

Esto mismo se puede hacer trabajando desde el directorio `Clase11`, sin entrar en 'test', marcando el camino hacia la carpeta que queremos renombrar.

```python
>>> os.chdir('..')                          # subo un nivel
>>> os.listdir('test')                      # miro qué hay en test
['carpeta_nueva']
>>> os.rename(os.path.join('test', 'carpeta_nueva'), os.path.join('test','carpeta_vieja'))
>>> os.listdir('test')
['carpeta_vieja']
```

La función `rename()` también es útil para mover un archivo o directorio, cambiando el camino (_path_) de acceso al archivo. Probá hacer esto:

```python
>>> os.rename(os.path.join('test','carpeta_vieja'), 'carpeta_vieja') # cambio el path
>>> os.listdir('test')                                  # test quedó vacío
[]
```

La carpeta `carpeta_vieja` ahora se encuentra en `Clase11`, y no dentro de `Clase11/test`.

**Ojo**: `rename()` funciona cuando el archivo (o directorio) no se cambia de disco (o más específicamente de una partición). Si querés mover un archivo del disco a un pendrive, por ejemplo, lo correcto es copiar el archivo al pendrive y luego borrarlo del disco. `rename()` no hace esto: no copia y borra, simplemente cambia el nombre. Para renombrar en caso que se pueda o copiar y borrar si lo primero no es posible, podés usar la función `move()` del módulo `shutil`. Este módulo es de más alto nivel y usa las primitivas de bajo nivel del módulo `os`. Al usar `os` tenemos un control más estricto de las operaciones. Las funciones de `shutil` pueden resultar más cómodas, pero en el camino pueden invocar a diversas funciones de bajo nivel del módulo `os`.


## Eliminar un directorio o un archivo

> :warning: **A continuación usaremos comandos que borran archivos sin pasar por ninguna papelera de reciclaje. Estas acciones no pueden deshacerse**: Usar con precaución, _un gran poder conlleva una gran responsabilidad_.


Podés eliminar un archivo usando la función `remove()`. También podés eliminar un directorio vacío usando `rmdir()`.

En el siguiente código trabajaremos en una carpeta que tiene esta estructura:
```
otra_carpeta
├── archivo.txt
└── subcarpeta
```

```python
>>> os.chdir('otra_carpeta')    # entro en otra_carpeta, que tiene
                                # una subcarpeta y un archivo de texto
>>> os.listdir()
['subcarpeta', 'archivo.txt']

>>> os.remove('archivo.txt')    # elimino el archivo
>>> os.listdir()
['subcarpeta']

>>> os.rmdir('subcarpeta')      # elimino la subcarpeta
>>> os.listdir()
[]
```

**Ojo**: `rmdir()` solamente puede borrar directorios si están vacíos.
Para eliminar un directorio no vacío, podés usar `rmtree()` del módulo `shutil`.

```python
>>> os.mkdir(os.path.join('test','carpeta'))                # creo nuevamente una carpeta
                                                            # dentro de test
>>> os.mkdir(os.path.join('test','carpeta', 'subcarpeta'))  # creo una subcarpeta en carpeta
>>> os.chdir('test')                                        # entro en test
>>> os.rmdir('carpeta')                                     # quiero eliminar carpeta
Traceback (most recent call last):

  File "<ipython-input-277-c4255042d84c>", line 1, in <module>
    os.rmdir('carpeta')

OSError: [Errno 39] Directory not empty: 'carpeta'

>>> import shutil

>>> shutil.rmtree('carpeta')
>>> os.listdir()
[]
```

## Recorriendo directorios con `os.walk()`

La función `walk()` del módulo `os` recorre el árbol de subdirectorios de un directorio dado: empieza por ese directorio y luego entra en cada subdirectorio y hace lo mismo, recursivamente (_top-down_). Para cada directorio que visita genera una tupla `(root, dirs, files)`, donde `root` es el camino a ese directorio, `dirs` es la lista de sus subdirectorios y `files` es la lista de sus archivos. Como genera los resultados de a uno, se usa en un ciclo `for`.

La función `walk()` recibe como único parámetro obligatorio el directorio donde comenzar a mirar (la raíz del árbol).

### Ejemplo

En este ejemplo se ve cómo se usa `os.walk()`.

```python
import os
for root, dirs, files in os.walk("."):
   for name in files:
      print(os.path.join(root, name))
   for name in dirs:
      print(os.path.join(root, name))
```


## Cambiar atributos de un archivo

Dependiendo del sistema operativo, un archivo puede tener asociadas diferentes fechas (de creación original, de modificación del contenido, de cambio en sus metadatos, de acceso para lectura).

Vamos a cambiar la fecha de modificación de un archivo. Para ello necesitás importar `os` y `datetime` (y `time`, para mostrar las fechas). Después, convertís la fecha elegida a `timestamp` y se la asociás al archivo con `utime`, que recibe el camino al archivo y una tupla con la fecha de último acceso y la de modificación, como se muestra acá abajo. La función `os.stat()` devuelve información sobre el archivo; entre otras cosas, su fecha de modificación (`st_mtime`) y la de último acceso (`st_atime`), como timestamps. Para mostrarlas usamos `ctime()`, del módulo `time`, que convierte un timestamp en una cadena con la fecha y la hora.

```python
import os
import datetime
import time

camino = '../Clase01/rebotes.py'

stats_archivo = os.stat(camino)
print(time.ctime(stats_archivo.st_mtime))  # fecha de modificación original

fecha_acceso = datetime.datetime(year = 2017, month = 9, day = 21, hour = 19, minute =51, second = 0)
fecha_modifi = datetime.datetime(year = 2012, month = 9, day = 24, hour = 12, minute =9, second = 24)

ts_acceso = fecha_acceso.timestamp()
ts_modifi = fecha_modifi.timestamp()
os.utime(camino, (ts_acceso, ts_modifi))

stats_archivo = os.stat(camino)
print(time.ctime(stats_archivo.st_mtime))  # fecha de modificación nueva
```

Si mirás la información del archivo '../Clase01/rebotes.py' desde tu gestor de archivos deberías ver las modificaciones.


[Contenidos](../Contenidos.md) \| [Anterior (2 Manejo de fechas y horas)](02_Fechas.md) \| [Próximo (4 Ordenar archivos en Python)](04_Ordenando_archivos.md)


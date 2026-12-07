[Contenidos](../Contenidos.md) \| [Anterior (4 Números)](04_Numeros.md) \| [Próximo (6 Cadenas)](06_Strings.md)

# 1.5 Línea de comandos

En esta sección comenzamos a hablar de la terminal, o la línea de comandos del sistema operativo. Es un programa que podés instalar como cualquier otro, aunque tanto en Windows como en Linux y Mac OS se instala junto con el sistema operativo, y aunque es la forma más primitiva de interactuar con la computadora, es también en muchos casos la más rápida, la más versátil, y la más segura.


### La línea de comandos:


La línea de comandos (command line) suele usarse para pedirle al sistema operativo cosas que se puedan escribir en una o dos líneas, tales como listar un directorio, moverse entre carpetas, borrar un archivo, ejecutar un programa.

Quienes usen Linux probablemente hayan usado "Terminal" para instalar o ejecutar algún programa. En sistemas Linux (Ubuntu en este caso) nos da esta bienvenida al ejecutarlo:
```
Bienvenido a Ubuntu 20.04.2 LTS (GNU/Linux 4.4.0)
Para ejecutar un comando como administrador (usuario "root") usar "sudo <comando>"
Ver "man sudo_root" para más detalles.

oski@flaquita:~$
```

Si usás Windows, abrí "Windows PowerShell".
```
Windows PowerShell
Copyright (C) Microsoft Corporation. All rights reserved.

Try the new cross-platform PowerShell https://aka.ms/pscore6

PS C:\Users\oski>
```

A las líneas  `oski@flaquita:~$`  en Linux y  `PS C:\Users\oski>`  en Windows se las llama _command prompt_ en inglés y es la forma que tiene la terminal de decirte "yo te estoy esperando a vos". Te está _preguntando_ (_prompting_) lo que debe hacer. 


### Dónde estamos

La línea de comandos facilita administrar archivos y espacios de almacenamiento, y lanzar programas. El sistema ejecuta los comandos que le digas sobre el directorio en el que estás, salvo que especifiques lo contrario.

_Nota_: Para los siguientes pasos puede serte útil abrir una instancia del programa Administrador de Archivos (File Manager en Windows o Nautilus, Dolphin o Thunar en Linux). Así verás lo que sucede en el disco en forma gráfica, además de lo que veas en la línea de comandos.

Normalmente al abrir una ventana terminal estamos en el directorio _home_ (hogar) de tu usuario (`~` y `\Users\oski`) en el disco `C:`.

`oski@flaquita:~$`

`PS C:\Users\oski>`


## Abramos "Ejercicios.zip"

Vamos a pedir ver el contenido del directorio _home_:

`oski@flaquita:~$ ls`

`PS C:\Users\oski> dir`

Verás la lista de archivos y directorios en ese lugar. Solo para estar seguros, tratá de encontrar un directorio llamado `ejercicios_python`. No debería existir aún. 

Ahora vamos a abrir el paquete [Ejercicios.zip](../Ejercicios.zip) para armar la estructura de directorios donde ordenar las soluciones a los ejercicios de cada clase. Fijate dónde guarda el navegador `Ejercicios.zip` al bajarlo (suele ser en `Downloads` o `Descargas`). En los ejemplos que siguen suponemos que está en `Downloads`.

#### En Linux y Mac

Vamos a usar el programa `unzip`, que suele venir instalado con el sistema operativo (si no lo tenés, en Ubuntu se instala con `sudo apt install unzip`). Primero pidámosle que nos muestre qué hay adentro del paquete, sin extraer nada:

`oski@flaquita:~$ unzip -l Downloads/Ejercicios.zip`

Te va a mostrar una lista con los archivos y directorios contenidos en `Ejercicios.zip` 

Fijate lo que hicimos: le pedimos al sistema operativo que ejecute un programa llamado `unzip` y que a ese programa le pase dos parámetros (`-l`  y  `Downloads/Ejercicios.zip`). El `-l` significa *listar*.

Ahora pidámosle que extraiga uno solo de esos archivos:

`oski@flaquita:~$ unzip Downloads/Ejercicios.zip ejercicios_python/readme.txt`

Notá que sacamos el `-l`: sin ese parámetro, `unzip` extrae.
Vas a ver el archivo `readme.txt` en el directorio que acaba de crear (`ejercicios_python` dentro del directorio en que estás trabajando).

Ahora pidámosle que abra todo el contenido del paquete. Si no le decimos que queremos un archivo en particular, `unzip` extrae todo.

`oski@flaquita:~$ unzip Downloads/Ejercicios.zip`

`unzip` inicia la extracción, crea los directorios que son necesarios para ubicar los archivos que extrae, y extrae los archivos del .zip en cada uno.  Encuentra que uno de ellos ya existe y te pregunta cómo querés solucionar el problema:

`replace ejercicios_python/readme.txt? [y]es, [n]o, [A]ll, [N]one, [r]ename:`

Contestale `y`

Listo. `unzip` recreó toda la estructura de directorios contenida en el .zip y puso cada archivo en su lugar. Sólo escribiste una línea para que lo haga.

_Cuidado:_ en `unzip` el parámetro `-x` no significa "extraer" sino "excluir": sirve para indicar archivos que *no* querés extraer.

#### En Windows

Windows no trae el programa `unzip`. Tenés dos opciones:

* Desde el Explorador de archivos: hacé clic derecho sobre `Ejercicios.zip`, elegí "Extraer todo..." y como destino indicá tu carpeta personal (por ejemplo `C:\Users\oski`), para que la carpeta `ejercicios_python` quede ahí.
* Desde la terminal (en Windows 10 o posterior), con el programa `tar`. Para listar el contenido del paquete y para extraerlo todo:

```
PS C:\Users\oski> tar -tf Downloads/Ejercicios.zip
PS C:\Users\oski> tar -xf Downloads/Ejercicios.zip
```

En `tar`, `-t` significa listar, `-x` extraer y `-f` indica cuál es el archivo comprimido.

Generalicemos esto que hicimos recién.


### Comandos, directorio de trabajo y parámetros.

_Nota:_ Habrás notado que en esta sección Windows usa el separador `\` pero nosotros usamos `/`. Esto nos permite escribir la misma línea en Linux y en Windows dado que ambos entienden `/`

En general para pedir cosas al sistema operativo decile *qué, dónde y cómo*: QUÉ querés que haga, DÓNDE querés que lo haga, y CÓMO querés que lo haga (con variaciones, por supuesto):

comando [donde] [parámetros]

_comando_: qué queremos que haga.
_donde_: archivos y/o directorios sobre los que queremos que actúe.
_parámetros_ detalles sobre cómo queremos que actúe.

comando: `unzip`
donde: `Downloads/Ejercicios.zip`
como: `-l`

Tanto _dónde_ como _parámetros_ son muchas veces opcionales. Si omitimos especificarlos toman sus valores por omisión (también llamados "por defecto"). 

Muchos comandos tienen nombres distintos en Windows y en Linux o Mac. Estos son los que usamos en esta sección:

| Acción | Windows (PowerShell) | Linux y Mac |
|---|---|---|
| Listar el contenido de un directorio | `dir` (también `ls`) | `ls` |
| Cambiar de directorio | `cd` | `cd` |
| Ver el contenido de un archivo | `type` (también `cat`) | `cat` |
| Borrar un archivo | `del` (también `rm`) | `rm` |
| Descomprimir un .zip | "Extraer todo..." o `tar -xf` | `unzip` |
| Ejecutar Python | `py` (o `python`) | `python3` |

Veamos algunos ejemplos. Los mostramos en Windows; en Linux o Mac usá el comando equivalente de la tabla.


### ¿Qué hay acá? 
Para saber qué contiene un directorio, usá `ls` (_list_, lista) o, en Windows, `dir` (_directory_, directorio). Devuelve una lista con los archivos y directorios contenidos donde vos digas. Veamos el directorio recién creado.

```code
C:\Users\oski> dir ejer*

    Directory: C:\Users\oski


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        2022-07-30   6:06 AM                ejercicios_python
```

```code
dir ejercicios_python/


    Directory: C:\Users\oski\ejercicios_python


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        2021-02-23   3:32 PM                Clase01
d-----        2021-02-23   3:34 PM                Clase02
d-----        2021-02-23   3:34 PM                Clase03
d-----        2021-02-23   3:34 PM                Clase04
d-----        2021-02-23   3:34 PM                Clase05
d-----        2021-02-23   3:34 PM                Clase06
d-----        2021-02-23   3:34 PM                Clase07
d-----        2021-02-23   3:34 PM                Clase08
d-----        2021-02-23   3:34 PM                Clase09
d-----        2021-02-23   3:34 PM                Clase10
d-----        2021-02-23   3:34 PM                Clase11
d-----        2021-03-10   9:53 AM                Data
-a----        2021-03-10   9:16 AM            106 readme.txt

```


## Cambiar el directorio de trabajo

Si queremos cambiar el directorio en el que estamos trabajando, usamos el comando `cd` (_change directory_, cambiar directorio). Por ejemplo, para ir al directorio destinado a resolver los ejercicios de la Clase 1 podrías decir:

```
cd ejercicios_python/Clase01
```

obteniendo

`PS C:\Users\oski\ejercicios_python\Clase01>`

Que es donde queremos estar.

_Nota: Mi nombre de usuario en este Windows es `oski` Adaptá el nombre al usuario que vos uses, o al directorio de trabajo (home) en tu Windows._


## Ver el contenido de un archivo
El comando `type` (en Linux y Mac, `cat`) te muestra lo que un archivo contiene. Evita que tengas que abrir un editor y buscar el archivo sólo para verlo.

```
PS C:\Users\oski\ejercicios_python\Clase10> type readme.txt
esta carpeta contiene los archivos .py correspondientes a la ejercitaciÃ³n de la clase 10
```
_Nota:_ La palabra "ejercitación" se lee mal por un problema de "encoding" o codificación de datos. Veremos esto más adelante. Es posible que en tu computadora se lea bien.


## Borrar un archivo
Si querés borrar rápidamente un archivo decile
```
del nombredelarchivo
```
(en Linux y Mac, `rm nombredelarchivo`).

Donde nombredelarchivo es el camino completo al archivo (fully qualified filename) por ejemplo `del C:/Users/oski/ejercicios_python/Clase10/readme.txt`

Si ya estás en el directorio donde está el archivo que querés borrar, no necesitás especificarlo:

```
PS C:\Users\oski\ejercicios_python\Clase10> del readme.txt
``` 

_Nota: Windows no es case-sensitive (sensible a mayúsculas) para nombres de archivos y directorios. Linux sí. Por eso conviene escribir siempre los nombres tal como son: `ejercicios_python`, `Clase01`, `Data`_.


## Caminos absolutos y caminos relativos

Notemos algo que es un poco sutil y aún así muy importante. Como decíamos antes, los comandos se ejecutan sobre el directorio en que estás. Por ejemplo, si estamos en un directorio donde existe un archivo `readme.txt` podemos simplemente decir 

``` 
PS C:\Users\oski\ejercicios_python\Clase01> type readme.txt
``` 

Sin embargo, si queremos ver un archivo `readme.txt` que está en _otro_ directorio (por ejemplo en `Clase02`), tenemos que especificar dónde está. Hay dos formas de referirnos a la ubicación de un archivo o directorio. Una es usando su nombre completo, lo que se llama un camino ó ("pathname") absoluto:

``` 
PS C:\Users\oski\ejercicios_python\Clase01> type C:/Users/oski/ejercicios_python/Clase02/readme.txt
``` 

Notá que estamos parados en `C:\Users\oski\ejercicios_python\Clase01` y nos estamos refiriendo al `readme.txt` que está en "el directorio de al lado" `C:\Users\oski\ejercicios_python\Clase02\`


Otra forma de referirnos a un directorio es especificar cómo llegar allí desde donde estamos:

``` 
PS C:\Users\oski\ejercicios_python\Clase01> type readme.txt
``` 
Se refiere al archivo `readme.txt` ubicado en este mismo directorio, o si queremos un `readme.txt` que está en un directorio aledaño:

``` 
PS C:\Users\oski\ejercicios_python\Clase01> type ../Clase02/readme.txt
``` 

Esto significa que _desde donde estamos_, vamos a "subir un directorio" (`../`) y luego bajar a `Clase02/` y trabajar con el archivo `readme.txt` que está ahí. Notá que eliminamos toda la parte del nombre del archivo que también está incluída en el directorio donde estamos, y la reemplazamos por `../`

Esta última forma, llamada "relative pathname" o camino relativo (relativo a donde estamos), es muy útil cuando tenés un conjunto de archivos en directorios cercanos (como los de las clases de esta materia) y se usará mucho en [Sección 3.3](../03_Contenedores_y_Errores/03_Llamados_desde_cmd.md#llamados-desde-consola)




[Contenidos](../Contenidos.md) \| [Anterior (4 Números)](04_Numeros.md) \| [Próximo (6 Cadenas)](06_Strings.md)

